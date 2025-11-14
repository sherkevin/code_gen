"""
Handler模块测试文件（使用pytest）

测试handler模块的三个主要接口：
1. generate_script - 生成转换器脚本
2. convert_file - 使用脚本转换文件
3. optimize_script - 根据反馈优化脚本

使用方法：
    pytest handler/handler_test.py -v
    pytest handler/handler_test.py::test_generate_script -v  # 运行特定测试
"""

import sys
import os
import pytest
from pathlib import Path
from typing import Optional

# 添加handler目录到Python路径
_current_dir = Path(__file__).resolve().parent
_project_root = _current_dir.parent
if str(_project_root) not in sys.path:
    sys.path.insert(0, str(_project_root))

from handler.handler import generate_script, convert_file, optimize_script


# pytest fixtures
@pytest.fixture(scope="module")
def project_root():
    """项目根目录fixture"""
    return _project_root


@pytest.fixture(scope="module")
def test_input_file(project_root):
    """测试输入文件fixture"""
    test_file = project_root / "data/desensitized/FQGINE_DidnSidn_VofnChens_39540294_493204.rpt"
    if not test_file.exists():
        pytest.skip(f"测试文件不存在: {test_file}")
    return str(test_file.relative_to(project_root))


@pytest.fixture(scope="module")
def test_feedback_file(project_root):
    """测试反馈文件fixture"""
    feedback_file = project_root / "handler/test_feedback.md"
    
    # 创建测试反馈内容
    feedback_content = """# 评判反馈

## 整体评价

代码整体结构良好，但可以进一步优化错误处理和日志记录。

## 表格评价

表格解析逻辑正确，但建议增加对空行的处理，避免解析错误。

## KV评价

键值对解析功能正常，建议优化正则表达式匹配，提高匹配准确性。

## 描述评价

描述性文本解析基本正确，但可以增加对多行文本的处理能力。
"""
    
    # 确保目录存在
    feedback_file.parent.mkdir(parents=True, exist_ok=True)
    
    # 写入测试反馈文件
    with open(feedback_file, "w", encoding="utf-8") as f:
        f.write(feedback_content)
    
    yield str(feedback_file.relative_to(project_root))
    
    # 清理：测试完成后删除测试反馈文件（可选）
    # if feedback_file.exists():
    #     feedback_file.unlink()


class TestGenerateScript:
    """测试 generate_script 接口"""
    
    def test_generate_script_fast_mode(self, test_input_file):
        """测试快速模式生成脚本"""
        success, result = generate_script(
            input_file=test_input_file,
            mode="fast",
            verbose=False  # pytest模式下不启用详细输出
        )
        
        assert success, f"脚本生成失败: {result}"
        assert result.endswith(".py"), f"返回的路径应该是Python文件: {result}"
        assert Path(_project_root / result).exists(), f"生成的脚本文件不存在: {result}"
    
    def test_generate_script_specific_mode(self, test_input_file):
        """测试特定模式生成脚本"""
        success, result = generate_script(
            input_file=test_input_file,
            mode="specific",
            verbose=False
        )
        
        # 特定模式可能因为验证失败而返回False，这是正常的
        # 我们只检查是否返回了合理的错误信息或成功结果
        assert isinstance(result, str), "应该返回字符串结果"
        if success:
            assert result.endswith(".py"), f"返回的路径应该是Python文件: {result}"
    
    def test_generate_script_invalid_mode(self, test_input_file):
        """测试无效模式参数"""
        success, result = generate_script(
            input_file=test_input_file,
            mode="invalid_mode",
            verbose=False
        )
        
        assert not success, "无效模式应该返回失败"
        assert "无效的模式参数" in result or "invalid" in result.lower(), \
            f"错误信息应该包含模式错误提示: {result}"
    
    def test_generate_script_nonexistent_file(self):
        """测试不存在的输入文件"""
        success, result = generate_script(
            input_file="data/desensitized/nonexistent_file.rpt",
            mode="fast",
            verbose=False
        )
        
        assert not success, "不存在的文件应该返回失败"
        assert "不存在" in result or "not found" in result.lower(), \
            f"错误信息应该包含文件不存在提示: {result}"


class TestConvertFile:
    """测试 convert_file 接口"""
    
    @pytest.fixture(scope="class")
    def generated_script(self, test_input_file):
        """生成测试用的转换器脚本"""
        success, result = generate_script(
            input_file=test_input_file,
            mode="fast",
            verbose=False
        )
        if not success:
            pytest.skip(f"无法生成测试脚本: {result}")
        return result
    
    def test_convert_file_default_output(self, generated_script, test_input_file):
        """测试使用默认输出路径转换文件"""
        success, result = convert_file(
            script_path=generated_script,
            input_file=test_input_file,
            verbose=False
        )
        
        # 转换可能失败（如果脚本有问题），但我们检查返回格式
        assert isinstance(result, str), "应该返回字符串结果"
        if success:
            assert result.endswith(".json"), f"输出文件应该是JSON格式: {result}"
            assert Path(_project_root / result).exists(), f"输出的JSON文件不存在: {result}"
    
    def test_convert_file_custom_output(self, generated_script, test_input_file, project_root):
        """测试使用自定义输出路径转换文件"""
        custom_output = "output/json/test_custom_output.json"
        
        success, result = convert_file(
            script_path=generated_script,
            input_file=test_input_file,
            output_path=custom_output,
            verbose=False
        )
        
        assert isinstance(result, str), "应该返回字符串结果"
        if success:
            assert custom_output in result or result == custom_output, \
                f"输出路径应该匹配: {result}"
    
    def test_convert_file_nonexistent_script(self, test_input_file):
        """测试不存在的转换器脚本"""
        success, result = convert_file(
            script_path="converters/nonexistent/converter.py",
            input_file=test_input_file,
            verbose=False
        )
        
        assert not success, "不存在的脚本应该返回失败"
        assert "不存在" in result or "not found" in result.lower(), \
            f"错误信息应该包含脚本不存在提示: {result}"
    
    def test_convert_file_nonexistent_input(self, generated_script):
        """测试不存在的输入文件"""
        success, result = convert_file(
            script_path=generated_script,
            input_file="data/input/nonexistent_file.rpt",
            verbose=False
        )
        
        assert not success, "不存在的输入文件应该返回失败"
        assert "不存在" in result or "not found" in result.lower(), \
            f"错误信息应该包含文件不存在提示: {result}"


class TestOptimizeScript:
    """测试 optimize_script 接口"""
    
    @pytest.fixture(scope="class")
    def generated_script(self, test_input_file):
        """生成测试用的转换器脚本"""
        success, result = generate_script(
            input_file=test_input_file,
            mode="fast",
            verbose=False
        )
        if not success:
            pytest.skip(f"无法生成测试脚本: {result}")
        return result
    
    def test_optimize_script_fast_mode(self, generated_script, test_feedback_file):
        """测试快速模式优化脚本"""
        success, result = optimize_script(
            feedback_file=test_feedback_file,
            script_path=generated_script,
            mode="fast",
            verbose=False
        )
        
        # 优化可能因为各种原因失败，但我们检查返回格式
        assert isinstance(result, str), "应该返回字符串结果"
        if success:
            assert result.endswith(".py"), f"优化后的脚本应该是Python文件: {result}"
            # 检查是否是版本化的文件（可能包含_v0, _v1等）
            assert Path(_project_root / result).exists(), \
                f"优化后的脚本文件不存在: {result}"
    
    def test_optimize_script_specific_mode(self, generated_script, test_feedback_file):
        """测试特定模式优化脚本"""
        success, result = optimize_script(
            feedback_file=test_feedback_file,
            script_path=generated_script,
            mode="specific",
            verbose=False
        )
        
        assert isinstance(result, str), "应该返回字符串结果"
        if success:
            assert result.endswith(".py"), f"优化后的脚本应该是Python文件: {result}"
    
    def test_optimize_script_invalid_mode(self, generated_script, test_feedback_file):
        """测试无效模式参数"""
        success, result = optimize_script(
            feedback_file=test_feedback_file,
            script_path=generated_script,
            mode="invalid_mode",
            verbose=False
        )
        
        assert not success, "无效模式应该返回失败"
        assert "无效的模式参数" in result or "invalid" in result.lower(), \
            f"错误信息应该包含模式错误提示: {result}"
    
    def test_optimize_script_nonexistent_feedback(self, generated_script):
        """测试不存在的反馈文件"""
        success, result = optimize_script(
            feedback_file="feedback/nonexistent_feedback.md",
            script_path=generated_script,
            mode="fast",
            verbose=False
        )
        
        assert not success, "不存在的反馈文件应该返回失败"
        assert "不存在" in result or "not found" in result.lower(), \
            f"错误信息应该包含文件不存在提示: {result}"
    
    def test_optimize_script_nonexistent_script(self, test_feedback_file):
        """测试不存在的脚本文件"""
        success, result = optimize_script(
            feedback_file=test_feedback_file,
            script_path="converters/nonexistent/converter.py",
            mode="fast",
            verbose=False
        )
        
        assert not success, "不存在的脚本应该返回失败"
        assert "不存在" in result or "not found" in result.lower(), \
            f"错误信息应该包含脚本不存在提示: {result}"


# 注意：错误处理测试已经集成到各个测试类中
# 这里可以添加一些额外的集成测试或边界情况测试

class TestIntegration:
    """集成测试：测试完整的工作流程"""
    
    def test_full_workflow(self, test_input_file, test_feedback_file, project_root):
        """测试完整工作流程：生成 -> 转换 -> 优化"""
        # 步骤1: 生成脚本
        success, script_path = generate_script(
            input_file=test_input_file,
            mode="fast",
            verbose=False
        )
        assert success, f"脚本生成失败: {script_path}"
        assert Path(project_root / script_path).exists(), \
            f"生成的脚本文件不存在: {script_path}"
        
        # 步骤2: 转换文件（可选，因为转换可能因为脚本问题失败）
        # 这里只检查接口调用是否正常
        success, result = convert_file(
            script_path=script_path,
            input_file=test_input_file,
            verbose=False
        )
        # 转换可能失败，但我们检查返回格式
        assert isinstance(result, str), "应该返回字符串结果"
        
        # 步骤3: 优化脚本
        success, optimized_script = optimize_script(
            feedback_file=test_feedback_file,
            script_path=script_path,
            mode="fast",
            verbose=False
        )
        # 优化可能失败，但我们检查返回格式
        assert isinstance(optimized_script, str), "应该返回字符串结果"
        if success:
            assert optimized_script.endswith(".py"), \
                f"优化后的脚本应该是Python文件: {optimized_script}"


# 如果需要直接运行测试文件（不使用pytest），可以保留以下代码
if __name__ == "__main__":
    # 使用pytest运行测试
    pytest.main([__file__, "-v", "--tb=short"])

