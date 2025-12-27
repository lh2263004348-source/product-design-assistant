#!/usr/bin/env python3
"""
Generate customized interview questions for product user research.
This script creates targeted interview questions based on product domain and target users.
"""

import sys
import argparse
import json

# Interview question templates by domain
QUESTION_TEMPLATES = {
    "general": {
        "pain_points": [
            "您目前在使用[相关产品/功能]时遇到的最大挑战是什么？",
            "您最希望通过[产品]解决什么问题？",
            "在使用现有解决方案时，有哪些让您感到不满意的地方？"
        ],
        "scenarios": [
            "您能描述一下使用[产品]的典型场景吗？",
            "您通常在什么情况下需要使用这个功能？",
            "使用这个产品的频率如何？在什么时间使用最多？"
        ],
        "expectations": [
            "您最希望[产品]具备哪些核心功能？",
            "如果有一个完美的解决方案，它会是什么样子？",
            "您最看重产品的哪些方面？（如易用性、速度、准确性等）"
        ],
        "workflows": [
            "您能描述一下完成[任务]的完整流程吗？",
            "在这个过程中，哪些步骤最耗时或最困难？",
            "您通常会借助哪些工具或方法来辅助这个过程？"
        ]
    },
    "b2b": {
        "pain_points": [
            "目前团队在工作中遇到的最大效率瓶颈是什么？",
            "现有工具在协作方面有哪些不足之处？",
            "哪些问题导致项目延期或成本增加？"
        ],
        "scenarios": [
            "团队通常如何协作完成一个项目？",
            "您能描述一个最近处理过的典型项目流程吗？",
            "不同角色之间如何分工和沟通？"
        ],
        "expectations": [
            "您希望新工具如何改善团队协作效率？",
            "对于数据安全和权限管理有什么要求？",
            "与现有系统集成的需求有哪些？"
        ],
        "workflows": [
            "请描述从需求提出到项目交付的完整流程",
            "审批流程通常包含哪些环节？",
            "需要与哪些部门或系统对接？"
        ]
    },
    "b2c": {
        "pain_points": [
            "使用现有产品时最让您感到失望的是什么？",
            "您曾经因为什么问题而放弃使用某个产品？",
            "有哪些需求目前还没有产品能很好地满足？"
        ],
        "scenarios": [
            "您通常在什么情况下会想到使用这类产品？",
            "使用产品的频率和时长大概是多少？",
            "您更倾向在手机还是电脑上使用？"
        ],
        "expectations": [
            "产品界面如何才能让您感到愉悦和高效？",
            "您希望个性化设置能达到什么程度？",
            "社交分享功能对您来说重要吗？"
        ],
        "workflows": [
            "描述一下您使用这类产品时的典型操作流程",
            "从开始使用到达到目的，通常需要多少步骤？",
            "哪些功能您希望一键就能完成？"
        ]
    },
    "enterprise": {
        "pain_points": [
            "当前系统在性能和稳定性方面存在哪些问题？",
            "大规模数据处理时遇到的主要挑战是什么？",
            "系统维护和升级过程中有哪些痛点？"
        ],
        "scenarios": [
            "系统需要支持多少并发用户？",
            "数据量和业务复杂度目前是什么级别？",
            "业务高峰期通常是什么情况？"
        ],
        "expectations": [
            "对于系统可用性和故障恢复有什么要求？",
            "合规性方面需要满足哪些标准？",
            "系统扩展性方面有什么规划？"
        ],
        "workflows": [
            "描述一下当前的业务流程和系统交互",
            "需要与多少个外部系统集成？",
            "数据同步和流程自动化的需求有哪些？"
        ]
    }
}


def generate_interview_questions(product_domain, target_user, product_type="general"):
    """
    Generate interview questions based on product domain and target users.

    Args:
        product_domain (str): Description of the product domain
        target_user (str): Description of target users
        product_type (str): Type of product (general/b2b/b2c/enterprise)

    Returns:
        dict: Structured interview questions organized by category
    """
    template = QUESTION_TEMPLATES.get(product_type, QUESTION_TEMPLATES["general"])

    questions = {}

    # Generate questions for each category
    for category, template_questions in template.items():
        questions[category] = {
            "title": get_category_title(category),
            "questions": [q.replace("[产品]", product_domain).replace("[相关产品/功能]", product_domain)
                         for q in template_questions]
        }

    return questions


def get_category_title(category):
    """Get Chinese title for question category."""
    titles = {
        "pain_points": "用户痛点",
        "scenarios": "使用场景",
        "expectations": "功能期望",
        "workflows": "工作流程"
    }
    return titles.get(category, category)


def print_questions(questions):
    """Print interview questions in a formatted way."""
    print("\n" + "=" * 80)
    print("用户访谈问题清单")
    print("=" * 80 + "\n")

    for category, data in questions.items():
        print(f"\n【{data['title']}】")
        print("-" * 80)
        for i, question in enumerate(data['questions'], 1):
            print(f"{i}. {question}")
        print()


def save_questions_to_file(questions, output_file):
    """Save interview questions to a file."""
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("用户访谈问题清单\n")
        f.write("=" * 80 + "\n\n")

        for category, data in questions.items():
            f.write(f"\n【{data['title']}】\n")
            f.write("-" * 80 + "\n")
            for i, question in enumerate(data['questions'], 1):
                f.write(f"{i}. {question}\n")
            f.write("\n")

    print(f"\n问题清单已保存到: {output_file}")


def main():
    parser = argparse.ArgumentParser(description='Generate interview questions for product research')
    parser.add_argument('--domain', required=True, help='Product domain description')
    parser.add_argument('--users', required=True, help='Target user description')
    parser.add_argument('--type', default='general',
                       choices=['general', 'b2b', 'b2c', 'enterprise'],
                       help='Product type')
    parser.add_argument('--output', help='Output file path (optional)')

    args = parser.parse_args()

    # Generate questions
    questions = generate_interview_questions(args.domain, args.users, args.type)

    # Display questions
    print_questions(questions)

    # Save to file if output path provided
    if args.output:
        save_questions_to_file(questions, args.output)

    print("\n使用建议:")
    print("1. 根据实际访谈情况，可以调整或增删问题")
    print("2. 每个类别建议控制在3-5个问题，避免访谈时间过长")
    print("3. 追问细节时，多问'为什么'来深入了解真实需求")
    print("4. 记录用户的原话，特别是具体的例子和数据")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n操作已取消")
        sys.exit(0)
    except Exception as e:
        print(f"\n错误: {str(e)}")
        sys.exit(1)
