#!/usr/bin/env python3
"""
Analyze interview data and transform business requirements into product requirements.
This script helps structure requirement analysis across 6 dimensions:
Background, Users, Pain Points, Value, Goals, and Data.
"""

import sys
import argparse
import json
from datetime import datetime

# Requirement analysis framework
ANALYSIS_FRAMEWORK = {
    "background": {
        "title": "背景分析",
        "description": "业务背景和市场环境分析",
        "key_points": [
            "市场现状和趋势",
            "业务机会和挑战",
            "技术环境和发展",
            "相关政策和法规"
        ]
    },
    "users": {
        "title": "用户分析",
        "description": "目标用户画像和特征分析",
        "key_points": [
            "用户群体划分",
            "用户角色和职责",
            "技术熟练度",
            "使用场景和频率"
        ]
    },
    "pain_points": {
        "title": "痛点分析",
        "description": "核心问题识别和分析",
        "key_points": [
            "主要痛点列表",
            "痛点影响程度",
            "痛点发生频率",
            "现有解决方案不足"
        ]
    },
    "value": {
        "title": "价值分析",
        "description": "用户价值和商业价值分析",
        "key_points": [
            "用户价值主张",
            "业务价值目标",
            "竞争优势",
            "ROI预期"
        ]
    },
    "goals": {
        "title": "目标分析",
        "description": "产品目标和成功指标",
        "key_points": [
            "产品愿景",
            "短期目标(3个月)",
            "中期目标(6个月)",
            "长期目标(12个月)"
        ]
    },
    "data": {
        "title": "数据指标",
        "description": "关键指标和测量方法",
        "key_points": [
            "核心KPI定义",
            "数据收集方法",
            "测量工具和技术",
            "数据分析计划"
        ]
    }
}


def parse_interview_data(interview_file=None):
    """
    Parse interview data from file or interactive input.

    Args:
        interview_file (str): Path to interview data file

    Returns:
        dict: Parsed interview data
    """
    interview_data = {"insights": [], "pain_points": [], "scenarios": [], "expectations": []}

    if interview_file:
        try:
            with open(interview_file, 'r', encoding='utf-8') as f:
                content = f.read()
                # Simple parsing - in practice, this could be more sophisticated
                interview_data["insights"] = [content]
        except FileNotFoundError:
            print(f"错误：找不到文件 {interview_file}", file=sys.stderr)
            sys.exit(1)
    else:
        print("请输入访谈要点（输入空行结束）:")
        print("-" * 80)
        lines = []
        while True:
            line = input()
            if line.strip() == "":
                break
            lines.append(line)

        interview_data["insights"] = ["\n".join(lines)]

    return interview_data


def analyze_requirements(interview_data, product_domain):
    """
    Analyze interview data across the 6 dimensions.

    Args:
        interview_data (dict): Parsed interview data
        product_domain (str): Product domain description

    Returns:
        dict: Structured requirement analysis
    """
    analysis = {}

    # Use LLM-like analysis (simulated here)
    # In practice, this could integrate with Claude API

    for dimension, framework in ANALYSIS_FRAMEWORK.items():
        analysis[dimension] = {
            "title": framework["title"],
            "description": framework["description"],
            "key_points": framework["key_points"],
            "analysis_content": generate_analysis_content(dimension, interview_data, product_domain)
        }

    return analysis


def generate_analysis_content(dimension, interview_data, product_domain):
    """
    Generate analysis content for a specific dimension.
    This is a template that should be customized based on actual insights.
    """
    if dimension == "background":
        return f"""基于访谈分析，{product_domain}的市场环境呈现以下特点：

• 市场现状：[根据访谈内容填写]
• 业务机会：[用户反映的需求缺口]
• 技术趋势：[技术发展带来的可能性]
• 政策环境：[相关政策和法规影响]

关键洞察：
• [来自访谈的关键发现1]
• [来自访谈的关键发现2]
• [来自访谈的关键发现3]"""

    elif dimension == "users":
        return f"""{product_domain}的目标用户群体分析：

主要用户角色：
• 角色1：[描述]
  - 特征：[技术熟练度、使用场景等]
  - 需求：[核心需求点]

• 角色2：[描述]
  - 特征：[技术熟练度、使用场景等]
  - 需求：[核心需求点]

用户画像总结：
• [用户共性特征]
• [用户差异点]
• [使用场景分布]"""

    elif dimension == "pain_points":
        return f"""用户核心痛点分析（基于访谈）：

• 痛点1：[具体问题描述]
  - 影响程度：[高/中/低]
  - 发生频率：[频繁/偶尔/罕见]
  - 当前解决方案：[用户现有应对方式]

• 痛点2：[具体问题描述]
  - 影响程度：[高/中/低]
  - 发生频率：[频繁/偶尔/罕见]
  - 当前解决方案：[用户现有应对方式]

痛点优先级排序：
1. [优先级高的痛点]
2. [次优先级的痛点]"""

    elif dimension == "value":
        return f"""产品价值主张分析：

用户价值：
• 效率提升：[具体量化指标，如节省时间x%]
• 体验改善：[用户感知的具体改进]
• 成本降低：[为用户节约的成本]

业务价值：
• 市场机会：[市场规模和增长预期]
• 竞争优势：[与现有产品的差异化]
• 商业回报：[收入、用户增长等预期]

价值实现路径：
1. [短期价值实现]
2. [中期价值实现]
3. [长期价值实现]"""

    elif dimension == "goals":
        return f"""产品目标设定：

产品愿景：[产品的长期愿景描述]

短期目标（3个月）：
• 目标1：[具体可衡量的目标]
• 目标2：[具体可衡量的目标]
• 成功标准：[明确的验收标准]

中期目标（6个月）：
• 目标1：[具体可衡量的目标]
• 目标2：[具体可衡量的目标]
• 成功标准：[明确的验收标准]

长期目标（12个月）：
• 目标1：[具体可衡量的目标]
• 目标2：[具体可衡量的目标]
• 成功标准：[明确的验收标准]"""

    elif dimension == "data":
        return f"""数据指标体系：

核心KPI：
• 用户指标：[日活DAU/月活MAU/留存率等]
• 功能指标：[核心功能使用率/完成率等]
• 业务指标：[转化率/收入/客单价等]
• 满意度指标：[NPS/CSAT等]

数据收集方案：
• 技术方案：[埋点方案/数据分析工具]
• 数据来源：[用户行为/业务数据/调研数据]
• 分析方法：[定量分析/定性分析/对比分析]

测量计划：
• 日常监控：[监控频率和指标]
• 效果评估：[A/B测试方案]
• 深度分析：[用户行为分析/漏斗分析]"""

    else:
        return "分析内容生成中..."


def print_analysis(analysis):
    """Print the requirement analysis in a formatted way."""
    print("\n" + "=" * 80)
    print("需求分析报告")
    print("=" * 80)
    print(f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 80 + "\n")

    for dimension, data in analysis.items():
        print(f"\n【{data['title']}】")
        print(f"说明: {data['description']}")
        print("-" * 80)
        print(data['analysis_content'])
        print()


def save_analysis_to_file(analysis, output_file, product_domain):
    """Save analysis to a markdown file."""
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(f"# {product_domain} - 需求分析报告\n\n")
        f.write(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write("---\n\n")

        for dimension, data in analysis.items():
            f.write(f"## {data['title']}\n\n")
            f.write(f"**{data['description']}**\n\n")
            f.write(f"**分析要点**:\n")
            for point in data['key_points']:
                f.write(f"• {point}\n")
            f.write("\n")
            f.write(f"**分析内容**:\n\n")
            f.write(data['analysis_content'])
            f.write("\n\n---\n\n")

    print(f"\n需求分析报告已保存到: {output_file}")


def main():
    parser = argparse.ArgumentParser(description='Analyze requirements from interview data')
    parser.add_argument('--domain', required=True, help='Product domain description')
    parser.add_argument('--interview', help='Path to interview data file (optional)')
    parser.add_argument('--output', help='Output file path (optional)')

    args = parser.parse_args()

    print("用户需求分析工具")
    print("-" * 80)
    print(f"产品领域: {args.domain}")
    print("-" * 80)

    # Parse interview data
    interview_data = parse_interview_data(args.interview)

    # Analyze requirements
    analysis = analyze_requirements(interview_data, args.domain)

    # Display analysis
    print_analysis(analysis)

    # Save to file if output path provided
    if args.output:
        save_analysis_to_file(analysis, args.output, args.domain)

    print("\n" + "=" * 80)
    print("分析完成！")
    print("\n下一步建议:")
    print("1. 根据实际情况填充各维度分析的具体内容")
    print("2. 与业务方和开发团队讨论分析结果")
    print("3. 基于分析结果进行竞品分析")
    print("4. 迭代优化需求分析文档")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n操作已取消")
        sys.exit(0)
    except Exception as e:
        print(f"\n错误: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
