import argparse
import json
import os
import random
import re
import secrets
from typing import Dict, Tuple


DATE_PATTERNS = [
    # ISO8601 with time and optional milliseconds and timezone
    r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?",
    # "YYYY-MM-DD HH:MM:SS(.fff)?"
    r"\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}:\d{2}(?:\.\d+)?",
    # YYYY-MM-DD or YYYY/MM/DD
    r"\d{4}[-/]\d{2}[-/]\d{2}",
    # DD/MM/YYYY
    r"\d{2}/\d{2}/\d{4}",
    # YYYYMMDD
    r"\b\d{8}\b",
]


# Numbers: prioritize scientific notation, then floats, then integers
SCIENTIFIC_NUMBER = r"(?P<sci>(?P<s_sign>[+-]?)(?P<s_int>\d+)(?:\.(?P<s_frac>\d+))?[eE](?P<e_sign>[+-]?)(?P<e_digits>\d+))"
FLOAT_NUMBER = r"(?P<float>(?P<f_sign>[+-]?)(?P<f_int>\d+)\.(?P<f_frac>\d+))"
INT_NUMBER = r"(?P<int>(?P<i_sign>[+-]?)(?P<i_digits>\d+))"


DATE_PATTERN = "|".join(DATE_PATTERNS)
NUMBER_PATTERN = rf"{SCIENTIFIC_NUMBER}|{FLOAT_NUMBER}|{INT_NUMBER}"


TOKEN_RE = re.compile(
    rf"(?P<date>{DATE_PATTERN})|(?P<number>{NUMBER_PATTERN})|(?P<word>[A-Za-z]+)|(?P<other>[^A-Za-z0-9]+)|(?P<any>.)"
)


def _random_digits(length: int, rng: random.Random) -> str:
    if length <= 0:
        return ""
    upper = 10 ** length
    value = rng.randrange(0, upper)
    return f"{value:0{length}d}"


def _randomize_integer(sign: str, digits: str, rng: random.Random) -> str:
    randomized = _random_digits(len(digits), rng)
    return f"{sign}{randomized}"


def _randomize_float(sign: str, int_part: str, frac_part: str, rng: random.Random) -> str:
    new_int = _random_digits(len(int_part), rng)
    new_frac = _random_digits(len(frac_part), rng)
    return f"{sign}{new_int}.{new_frac}"


def _randomize_scientific(
    sign: str,
    int_part: str,
    frac_part: str | None,
    exp_sign: str,
    exp_digits: str,
    rng: random.Random,
) -> str:
    new_int = _random_digits(len(int_part), rng)
    new_frac = _random_digits(len(frac_part), rng) if frac_part else None
    new_exp = _random_digits(len(exp_digits), rng)
    mantissa = f"{sign}{new_int}"
    if new_frac is not None:
        mantissa += f".{new_frac}"
    return f"{mantissa}e{exp_sign}{new_exp}"


def randomize_number(txt: str, rng: random.Random) -> str:
    # Use dedicated full matches to avoid ambiguity in the big alternation
    m_sci = re.fullmatch(SCIENTIFIC_NUMBER, txt)
    if m_sci:
        return _randomize_scientific(
            m_sci.group("s_sign") or "",
            m_sci.group("s_int"),
            m_sci.group("s_frac"),
            m_sci.group("e_sign") or "",
            m_sci.group("e_digits"),
            rng,
        )
    m_float = re.fullmatch(FLOAT_NUMBER, txt)
    if m_float:
        return _randomize_float(
            m_float.group("f_sign") or "",
            m_float.group("f_int"),
            m_float.group("f_frac"),
            rng,
        )
    m_int = re.fullmatch(INT_NUMBER, txt)
    if m_int:
        return _randomize_integer(m_int.group("i_sign") or "", m_int.group("i_digits"), rng)
    return txt


def _generate_base_word(rng: random.Random, length: int) -> str:
    return "".join(rng.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(length))


def _apply_case_pattern(source: str, target: str) -> str:
    if source.isupper():
        return target.upper()
    if source.islower():
        return target.lower()
    if source.istitle():
        return target.capitalize()
    out_chars = []
    for i, ch in enumerate(target):
        if i < len(source) and source[i].isalpha() and source[i].isupper():
            out_chars.append(ch.upper())
        else:
            out_chars.append(ch.lower())
    return "".join(out_chars)


def map_word(word: str, mapping: Dict[str, str], reverse: Dict[str, str], rng: random.Random) -> str:
    key = word
    if key in mapping:
        base = mapping[key]
    else:
        target_len = len(word)
        while True:
            candidate = _generate_base_word(rng, target_len)
            if candidate not in reverse:
                break
        mapping[key] = candidate
        reverse[candidate] = key
        base = candidate
    return _apply_case_pattern(word, base)


def load_mapping(path: str | None) -> Tuple[Dict[str, str], Dict[str, str]]:
    if not path or not os.path.exists(path):
        return {}, {}
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            if not isinstance(data, dict):
                return {}, {}
            forward = {str(k): str(v) for k, v in data.items()}
            reverse = {v: k for k, v in forward.items()}
            return forward, reverse
    except Exception:
        return {}, {}


def save_mapping(path: str, mapping: Dict[str, str]) -> None:
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(mapping, f, ensure_ascii=False, indent=2)
    except Exception:
        pass


def process_file(
    input_path: str,
    output_path: str,
    rng: random.Random,
    word_map: Dict[str, str],
    reverse_map: Dict[str, str],
) -> None:
    with open(input_path, "r", encoding="utf-8", errors="ignore") as fin, \
        open(output_path, "w", encoding="utf-8") as fout:
        for line in fin:
            pieces: list[str] = []
            # For context-aware handling, we inspect neighbor characters around tokens
            matches = list(TOKEN_RE.finditer(line))
            protected_unit_suffixes = {"ns", "us", "ms", "s", "m", "h", "d"}
            for idx, m in enumerate(matches):
                group = m.lastgroup
                token_text = m.group()
                start, end = m.span()
                prev_char = line[start - 1] if start > 0 else ""
                next_char = line[end] if end < len(line) else ""

                if group == "date":
                    pieces.append(token_text)
                    continue

                if group == "number":
                    # Determine if number is directly adjacent to letters
                    left_is_letter = prev_char.isalpha()
                    right_is_letter = next_char.isalpha()

                    should_randomize = True
                    if left_is_letter or right_is_letter:
                        # If attached to a known time unit suffix (e.g., 2m, 17s), allow randomization
                        if right_is_letter:
                            # Peek the immediate following word token if present
                            if idx + 1 < len(matches) and matches[idx + 1].lastgroup == "word" and matches[idx + 1].start() == end:
                                suffix_word = matches[idx + 1].group().lower()
                                if suffix_word in protected_unit_suffixes:
                                    should_randomize = True
                                else:
                                    should_randomize = False
                            else:
                                should_randomize = False
                        else:
                            # Number attached on the left to letters (e.g., cm2), do not randomize
                            should_randomize = False

                    if should_randomize:
                        pieces.append(randomize_number(token_text, rng))
                    else:
                        pieces.append(token_text)
                    continue

                if group == "word":
                    # If this word is immediately following a number and is a protected unit, keep as-is
                    if idx > 0 and matches[idx - 1].lastgroup == "number" and matches[idx - 1].end() == start:
                        if token_text.lower() in protected_unit_suffixes:
                            pieces.append(token_text)
                            continue
                    # Otherwise map the word
                    pieces.append(map_word(token_text, word_map, reverse_map, rng))
                    continue

                # other: symbols, whitespace, punctuation, kept as-is
                pieces.append(token_text)
            if pieces:
                fout.write("".join(pieces))
            else:
                # Preserve lines that produce no tokens (e.g., truly empty lines)
                fout.write(line)


def main() -> None:
    parser = argparse.ArgumentParser(description="Log desensitizer: randomize words and numbers, keep dates and symbols.")
    parser.add_argument("input", help="Input log file path")
    parser.add_argument("output", help="Output log file path")
    parser.add_argument("--seed", type=int, default=None, help="Random seed for reproducibility (default: random)")
    parser.add_argument("--map-file", dest="map_file", default=None, help="Mapping JSON file for word mappings")
    parser.add_argument("--persist-map", dest="persist_map", action="store_true", help="Persist mapping to --map-file after processing")
    args = parser.parse_args()

    # 如果未指定 seed，则生成随机 seed
    if args.seed is None:
        args.seed = secrets.randbits(32)  # 生成 32 位随机整数
        print(f"Using random seed: {args.seed}")

    rng = random.Random(args.seed)
    forward_map, reverse_map = load_mapping(args.map_file)

    process_file(args.input, args.output, rng, forward_map, reverse_map)

    if args.map_file and args.persist_map:
        save_mapping(args.map_file, forward_map)


if __name__ == "__main__":
    main()


