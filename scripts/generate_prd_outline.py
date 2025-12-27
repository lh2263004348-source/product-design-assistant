#!/usr/bin/env python3
"""
Generate PRD (Product Requirements Document) outline based on previous deliverables.
This script automatically structures a comprehensive PRD from interview data,
requirement analysis, competitive analysis, and design deliverables.
"""

import sys
import argparse
import json
from datetime import datetime


def load_previous_deliverables(interview_file=None, analysis_file=None,
                                 competitive_file=None, design_file=None):
    """
    Load data from previous deliverables.

    Args:
        interview_file (str): Path to interview data
        analysis_file (str): Path to requirement analysis
        competitive_file (str): Path to competitive analysis
        design_file (str): Path to design deliverables

    Returns:
        dict: Combined data from all available deliverables
    """
    data = {
        "product_name": "",
        "product_domain": "",
        "interview_insights": [],
        "user_personas": [],
        "pain_points": [],
        "competitive_insights": {},
        "design_concepts": {}
    }

    # In practice, these would parse actual files
    # For now, we'll create a structure that can be filled in

    return data


def generate_prd_outline(data, product_name="新产品"):
    """
    Generate a comprehensive PRD outline.

    Args:
        data (dict): Combined data from previous phases
        product_name (str): Name of the product

    Returns:
        dict: Structured PRD outline
    """

    prd = {
        "document_info": {
            "title": f"{product_name} - 产品需求文档",
            "version": "1.0",
            "date": datetime.now().strftime("%Y-%m-%d"),
            "author": "产品团队",
            "status": "草案"
        },
        "sections": {
            "product_overview": generate_product_overview(data),
            "target_users": generate_target_users(data),
            "functional_requirements": generate_functional_requirements(data),
            "non_functional_requirements": generate_non_functional_requirements(data)
        }
    }

    return prd


def generate_product_overview(data):
    """Generate Product Overview section."""
    return {
        "section_title": "产品概述",
        "content": {
            "product_vision": {
                "title": "产品愿景",
                "description": "描述产品的长期愿景和核心价值主张",
                "template": """[产品名称]致力于通过[核心技术/方法]，
解决[目标用户]在[具体场景]中的[核心痛点]，
实现[期望达到的效果]，创造[用户价值]和[商业价值]。"""
            },
            "product_objectives": {
                "title": "产品目标",
                "description": "明确产品的短期和长期目标",
                "short_term": """短期目标（3个月内）：
- 完成核心功能MVP开发
- 获得[数量]个种子用户
- 实现[具体指标]达到[数值]""",
                "mid_term": """中期目标（6个月内）：
- 完善产品功能矩阵
- 用户规模达到[数量]
- 用户满意度达到[数值]分""",
                "long_term": """长期目标（12个月内）：
- 成为[领域]的领先产品
- 服务[数量]用户
- 实现[具体商业价值]"""
            },
            "value_proposition": {
                "title": "价值主张",
                "user_value": """• 效率提升：[具体描述，如'节省时间30%']
• 体验改善：[具体描述，如'操作步骤减少50%']
• 成本降低：[具体描述，如'降低运营成本20%']""",
                "business_value": """• 市场机会：[市场规模和增长预期]
• 竞争优势：[相比竞品的差异化优势]
• 商业回报：[具体的收入、用户增长预期]"""
            },
            "success_metrics": {
                "title": "成功指标",
                "description": "定义衡量产品成功的关键指标",
                "template": """核心KPI：
1. 用户指标
   - DAU/MAU：[目标值]
   - 留存率：[次日/7日/30日留存目标]

2. 功能指标
   - 核心功能使用率：[目标值]
   - 功能完成率：[目标值]

3. 业务指标
   - 转化率：[目标值]
   - 收入：[目标值]

4. 满意度指标
   - NPS：[目标值]
   - CSAT：[目标值]"""
            }
        }
    }


def generate_target_users(data):
    """Generate Target Users section."""
    return {
        "section_title": "目标用户",
        "content": {
            "user_personas": {
                "title": "用户画像",
                "description": "详细描述目标用户的特征和需求",
                "primary_persona": """主要用户画像（Persona 1）：

• 基本信息
  - 姓名：[代表性用户名]
  - 年龄：[年龄段]
  - 职业：[职位/角色]
  - 技术水平：[高/中/低]

• 使用场景
  - 使用频率：[每日/每周/每月]
  - 使用时长：[单次使用时长]
  - 使用设备：[PC/移动端/平板]

• 核心需求
  - 功能需求：[具体功能需求]
  - 体验需求：[易用性、性能等要求]

• 痛点和挑战
  - 主要痛点：[描述具体问题]
  - 次要痛点：[描述次要问题]""",
                "secondary_personas": """次要用户画像（Persona 2 & 3）：

• 用户画像 2：[描述]
  - 特征：[关键特征]
  - 需求：[核心需求]

• 用户画像 3：[描述]
  - 特征：[关键特征]
  - 需求：[核心需求]"""
            },
            "user_stories": {
                "title": "用户故事",
                "description": "具体的用户使用场景和故事",
                "template": """核心用户故事：

1. 作为[用户角色]，我希望[功能需求]，以便[达成目标]
   - 验收标准：[明确的验收条件]
   - 优先级：[高/中/低]

2. 作为[用户角色]，我希望[功能需求]，以便[达成目标]
   - 验收标准：[明确的验收条件]
   - 优先级：[高/中/低]

3. 作为[用户角色]，我希望[功能需求]，以便[达成目标]
   - 验收标准：[明确的验收条件]
   - 优先级：[高/中/低]"""
            },
            "use_cases": {
                "title": "使用场景",
                "description": "典型使用场景和工作流程",
                "primary_scenario": """主要使用场景：

场景 1：[场景名称]
• 触发条件：[什么情况下会发生]
• 主要流程：
  1. [步骤1]
  2. [步骤2]
  3. [步骤3]
• 预期结果：[用户期望的结果]

场景 2：[场景名称]
• 触发条件：[什么情况下会发生]
• 主要流程：
  1. [步骤1]
  2. [步骤2]
  3. [步骤3]
• 预期结果：[用户期望的结果]"""
            }
        }
    }


def generate_functional_requirements(data):
    """Generate Functional Requirements section."""
    return {
        "section_title": "功能需求",
        "content": {
            "feature_overview": {
                "title": "功能概览",
                "description": "产品整体功能架构",
                "version_planning": """版本规划：

V1.0（MVP）- [发布日期]
• 核心功能1：[简要描述]
• 核心功能2：[简要描述]

V1.1（增强版）- [发布日期]
• 新增功能1：[简要描述]
• 功能优化1：[简要描述]

V1.2（完善版）- [发布日期]
• 高级功能1：[简要描述]
• 功能优化2：[简要描述]"""
            },
            "core_features": {
                "title": "核心功能需求",
                "feature_1": """功能1：[功能名称]

• 功能描述
  [详细描述功能的作用和目的]

• 用户故事
  作为[用户角色]，我希望[功能需求]，以便[达成目标]

• 功能流程
  1. [步骤描述]
  2. [步骤描述]
  3. [步骤描述]

• 输入/输出
  - 输入：[输入数据/操作]
  - 输出：[输出结果/反馈]

• 业务规则
  [功能相关的业务规则和约束条件]

• 异常情况
  [可能的异常情况及处理方式]

• 验收标准
  ✓ [明确的验收标准]
  ✓ [明确的验收标准]
  ✓ [明确的验收标准]"""
            },
            "feature_detailed_specs": """详细功能规格：

每个核心功能都应包含：
• 功能ID：[唯一标识符]
• 功能名称：[简洁的功能名称]
• 优先级：[高/中/低]
• 类别：[核心功能/辅助功能/增强功能]
• 用户角色：[目标用户角色]
• 使用频率：[高频/中频/低频]

功能描述：
• 目标：[功能要实现的目标]
• 场景：[使用场景]
• 流程：[详细的业务流程]
• 规则：[业务规则和技术约束]

数据需求：
• 输入数据：[需要的输入数据]
• 输出数据：[生成的输出数据]
• 数据验证：[数据验证规则]

界面需求：
• 界面元素：[需要的界面组件]
• 交互方式：[用户交互方式]
• 响应反馈：[系统反馈方式]"""
        }
    }


def generate_non_functional_requirements(data):
    """Generate Non-Functional Requirements section."""
    return {
        "section_title": "非功能需求",
        "content": {
            "performance_requirements": {
                "title": "性能需求",
                "description": "系统性能指标和要求",
                "template": """性能指标：

• 响应时间
  - 页面加载时间：≤ [N] 秒
  - 功能操作响应：≤ [N] 秒
  - 数据查询时间：≤ [N] 秒

• 并发支持
  - 同时在线用户：[数量]
  - 并发请求数：[数量]
  - 峰值负载支持：[TPS]

• 数据处理能力
  - 日处理数据量：[数据量]
  - 批量处理时间：[时间要求]
  - 数据同步频率：[频率要求]

• 系统可用性
  - 正常运行时间：≥ [N]%
  - 故障恢复时间：≤ [N] 分钟
  - 计划维护窗口：[时间窗口]"""
            },
            "security_requirements": {
                "title": "安全需求",
                "description": "系统和数据安全要求",
                "template": """安全要求：

• 身份认证
  - 认证方式：[用户名密码/手机验证/企业SSO]
  - 密码策略：[长度/复杂度/过期时间]
  - 多因素认证：[是否需要]

• 授权管理
  - 权限模型：[RBAB/ABAC]
  - 角色定义：[各角色权限]
  - 权限粒度：[数据级/功能级]

• 数据安全
  - 数据加密：[传输加密/存储加密]
  - 敏感信息：[脱敏规则]
  - 数据备份：[备份策略]

• 合规要求
  - 法规遵从：[GDPR/网络安全法等]
  - 审计日志：[记录内容和保存期限]
  - 隐私保护：[数据使用和共享规则]"""
            },
            "usability_requirements": {
                "title": "易用性需求",
                "description": "用户体验和易用性要求",
                "template": """易用性要求：

• 界面设计
  - 设计规范：[遵循的设计体系]
  - 响应式设计：[支持的设备类型]
  - 加载状态：[加载提示/进度展示]

• 用户引导
  - 新手引导：[是否需要/引导方式]
  - 帮助文档：[文档类型和覆盖率]
  - 提示信息：[错误提示/操作提示]

• 可访问性
  - 无障碍支持：[支持级别]
  - 多语言支持：[支持哪些语言]
  - 浏览器兼容：[支持的浏览器和版本]

• 交互体验
  - 操作效率：[常用操作的便捷性]
  - 反馈机制：[操作反馈的及时性]
  - 错误处理：[错误提示的友好性]"""
            },
            "scalability_requirements": {
                "title": "可扩展性需求",
                "description": "系统扩展性和灵活性要求",
                "template": """可扩展性：

• 功能扩展
  - 新功能接入：[扩展方式]
  - 插件机制：[是否支持插件]
  - 定制开发：[定制能力]

• 数据扩展
  - 数据存储：[存储容量规划]
  - 数据处理：[处理能力的扩展性]
  - 数据集成：[第三方数据接入]

• 架构设计
  - 微服务架构：[服务拆分策略]
  - 服务治理：[服务管理方案]
  - 负载均衡：[负载均衡机制]

• 技术升级
  - 版本升级：[升级策略]
  - 技术选型：[技术的前瞻性]
  - 向后兼容：[兼容性保障]"""
            }
        }
    }


def print_prd_outline(prd):
    """Print the PRD outline in a formatted way."""
    print("=" * 80)
    print(f"{prd['document_info']['title']}")
    print("=" * 80)
    print(f"版本: {prd['document_info']['version']}")
    print(f"生成日期: {prd['document_info']['date']}")
    print(f"状态: {prd['document_info']['status']}")
    print("=" * 80)

    for section_key, section_data in prd['sections'].items():
        print(f"\n# {section_data['section_title']}")
        print("-" * 80)

        for content_key, content_data in section_data['content'].items():
            if isinstance(content_data, str):
                print(f"\n## {content_data[:20]}...")
            else:
                print(f"\n## {content_data.get('title', content_key)}")
                if 'description' in content_data:
                    print(f"**{content_data['description']}**\n")
                if 'template' in content_data:
                    print(content_data['template'])


def save_prd_to_file(prd, output_file):
    """Save PRD to a markdown file."""
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(f"# {prd['document_info']['title']}\n\n")
        f.write(f"**版本**: {prd['document_info']['version']}  ")
        f.write(f"**生成时间**: {prd['document_info']['date']}  ")
        f.write(f"**状态**: {prd['document_info']['status']}  ")
        f.write(f"**作者**: {prd['document_info']['author']}\n\n")
        f.write("---\n\n")

        for section_key, section_data in prd['sections'].items():
            f.write(f"# {section_data['section_title']}\n\n")

            for content_key, content_data in section_data['content'].items():
                if isinstance(content_data, str):
                    f.write(content_data)
                    f.write("\n\n")
                else:
                    if 'title' in content_data:
                        f.write(f"## {content_data['title']}\n\n")
                    if 'description' in content_data:
                        f.write(f"**{content_data['description']}**\n\n")
                    if 'template' in content_data:
                        f.write(content_data['template'])
                        f.write("\n\n")

                    # Handle nested content
                    for key, value in content_data.items():
                        if key not in ['title', 'description', 'template']:
                            if isinstance(value, str):
                                f.write(value)
                                f.write("\n\n")

            f.write("---\n\n")

    print(f"PRD大纲已保存到: {output_file}")


def main():
    parser = argparse.ArgumentParser(description='Generate PRD outline from research data')
    parser.add_argument('--name', required=True, help='Product name')
    parser.add_argument('--interview', help='Path to interview data')
    parser.add_argument('--analysis', help='Path to requirement analysis')
    parser.add_argument('--competitive', help='Path to competitive analysis')
    parser.add_argument('--design', help='Path to design deliverables')
    parser.add_argument('--output', help='Output file path')

    args = parser.parse_args()

    print("产品需求文档(PRD)生成工具")
    print("-" * 80)
    print(f"产品名称: {args.name}")
    print("-" * 80)

    # Load previous deliverables
    data = load_previous_deliverables(
        args.interview,
        args.analysis,
        args.competitive,
        args.design
    )

    # Update product name
    data["product_name"] = args.name
    data["product_domain"] = args.name

    # Generate PRD outline
    prd = generate_prd_outline(data, args.name)

    # Display PRD outline
    print_prd_outline(prd)

    # Save to file if output path provided
    if args.output:
        save_prd_to_file(prd, args.output)

    print("\n" + "=" * 80)
    print("PRD大纲生成完成！")
    print("\n下一步建议:")
    print("1. 根据实际资料填充各部分具体内容")
    print("2. 与相关方（业务、技术、设计）评审PRD大纲")
    print("3. 完善功能细节和技术方案")
    print("4. 使用Word模板生成最终PRD文档")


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
