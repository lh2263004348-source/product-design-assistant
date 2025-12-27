# 产品设计助手 Skill - 使用指南

## 技能概述

"产品设计助手"是一个全面的产品设计工作流程自动化工具，帮助用户从用户访谈开始到生成完整的PRD文档，提供全流程支持。

**核心功能**：
- 自动化生成用户访谈问题清单
- 结构化需求分析报告
- 竞品分析框架（用户体验五要素）
- PRD文档大纲生成
- 配套模板和参考指南

## 项目目录结构

```
product-design-assistant/
├── SKILL.md                                      # 技能主文件（已创建）
├── scripts/                                      # Python自动化脚本
│   ├── generate_interview_questions.py          # 访谈问题生成器
│   ├── analyze_requirements.py                  # 需求分析工具
│   └── generate_prd_outline.py                  # PRD大纲生成器
├── references/                                   # 参考文档
│   ├── interview_guide.md                       # 访谈指导手册
│   ├── requirements_analysis_framework.md      # 需求分析框架
│   ├── competitive_analysis_framework.md       # 竞品分析方法论
│   ├── design_principles.md                     # 产品设计原则
│   └── prd_template_guide.md                    # PRD编写指南
└── assets/                                       # 模板文件
    ├── interview_template.docx                  # 访谈记录模板（已生成）
    ├── requirements_analysis_template.docx      # 需求分析模板（已生成）
    ├── competitive_analysis_template.csv        # 竞品分析模板（CSV格式）
    ├── prd_template.docx                        # PRD模板（已生成）
    └── create_templates.js                      # 模板生成脚本
```

## 使用方法

### 1. 用户访谈阶段

**使用脚本生成访谈问题：**
```bash
cd scripts
python generate_interview_questions.py \
  --domain "智能家居控制APP" \
  --users "25-40岁年轻家庭用户" \
  --type b2c \
  --output ../outputs/interview_questions.txt
```

**参数说明：**
- `--domain`: 产品领域描述（如：智能家居控制APP）
- `--users`: 目标用户描述（如：25-40岁年轻家庭用户）
- `--type`: 产品类型（general/b2b/b2c/enterprise）
- `--output`: 输出文件路径（可选）

**使用参考文档：**
- 阅读 `references/interview_guide.md` 了解访谈技巧
- 使用 `assets/interview_template.docx` 记录访谈内容

### 2. 需求分析阶段

**使用脚本分析需求：**
```bash
cd scripts
python analyze_requirements.py \
  --domain "智能家居控制APP" \
  --output ../outputs/requirements_analysis.md
```

**参数说明：**
- `--domain`: 产品领域描述
- `--interview`: 访谈数据文件路径（如有）
- `--output`: 输出分析报告路径（可选）

**使用参考文档：**
- 阅读 `references/requirements_analysis_framework.md` 了解六维度分析法
- 使用 `assets/requirements_analysis_template.docx` 编写正式报告

### 3. 竞品分析阶段

**使用Excel模板：**
1. 打开 `assets/competitive_analysis_template.csv`
2. 导入Excel（数据 → 从文本/CSV）
3. 在相应工作表中填写竞品信息

**分析维度：**
- **战略层**：产品定位、价值主张、目标用户、商业模式
- **范围层**：功能完整性、特色功能、功能优先级
- **结构层**：信息架构、导航结构、用户流程
- **框架层**：界面布局、视觉层次、导航设计
- **表现层**：视觉美感、色彩方案、情感体验

**使用参考文档：**
- 阅读 `references/competitive_analysis_framework.md` 了解五要素分析法

### 4. PRD生成阶段

**使用脚本生成PRD大纲：**
```bash
cd scripts
python generate_prd_outline.py \
  --name "智能家居控制APP" \
  --output ../outputs/prd_outline.md
```

**参数说明：**
- `--name`: 产品名称
- 其他参数可根据需要添加前期输出文件

**使用参考文档：**
- 阅读 `references/prd_template_guide.md` 了解PRD编写规范
- 使用 `assets/prd_template.docx` 编写正式PRD

### 5. 产品设计阶段

**使用设计原则文档：**
- 阅读 `references/design_principles.md` 了解设计方法论
- 使用设计模板创建用户流程图和线框图

## 输出文件结构

建议在项目目录下创建 `outputs` 文件夹存放输出文件：

```
outputs/
├── interview_questions.txt          # 访谈问题清单
├── interview_records/                 # 访谈记录文档
├── requirements_analysis.md          # 需求分析报告
├── competitive_analysis.xlsx         # 竞品分析Excel
├── prd_outline.md                    # PRD大纲
├── prd_documents/                     # PRD文档
└── design_documents/                  # 设计文档
```

## 完整工作流程示例

### Scenario：为新产品方向创建完整PRD

假设用户说："我有一个新的智能家居产品方向，请协助我完成从需求分析到PRD的全流程"

**Step 1：生成访谈问题**（1小时）
```bash
cd D:\cc\product-design-assistant\scripts
python generate_interview_questions.py \
  --domain "智能家居控制平台" \
  --users "25-45岁中产家庭用户" \
  --type b2c \
  --output ../outputs/interview_questions.txt
```

**Step 2：执行用户访谈**（3-5天）
- 使用生成的访谈问题
- 访谈3-5位目标用户
- 使用 `interview_template.docx` 记录

**Step 3：需求分析**（2-3天）
- 整理访谈记录
- 运行分析脚本
- 撰写需求分析报告

**Step 4：竞品分析**（2-3天）
- 选择3个竞品
- 使用竞品分析模板填写
- 完成五要素分析

**Step 5：生成PRD大纲**（1天）
- 运行PRD生成脚本
- 生成PRD大纲

**Step 6：完善PRD**（3-5天）
- 基于大纲编写完整PRD
- 团队评审和修改
- 最终定稿

**总计时间**：约2-3周完成从0到1的PRD

## 模板文件使用说明

### Word模板（.docx）
已生成的模板文件可以直接使用：
- **interview_template.docx** - 访谈记录模板
- **requirements_analysis_template.docx** - 需求分析模板
- **prd_template.docx** - PRD文档模板

### CSV模板（.csv）
- **competitive_analysis_template.csv** - 竞品分析模板
  - 使用Excel打开（文件 → 打开 → 选择CSV）
  - 或导入Excel（数据 → 从文本/CSV）

### 如何生成缺失的模板

如果缺少PPT模板，可以手动运行：
```bash
cd assets
python create_ppt_template.py
```

## 文件清单

✅ 已创建的文件：
1. SKILL.md - 技能主文件（完整的工作流程说明）
2. scripts/generate_interview_questions.py - 访谈问题生成器
3. scripts/analyze_requirements.py - 需求分析脚本
4. scripts/generate_prd_outline.py - PRD大纲生成器
5. references/interview_guide.md - 访谈指导手册
6. references/requirements_analysis_framework.md - 需求分析框架
7. references/competitive_analysis_framework.md - 竞品分析方法论
8. references/design_principles.md - 产品设计原则
9. references/prd_template_guide.md - PRD编写指南
10. assets/interview_template.docx - 访谈记录模板
11. assets/requirements_analysis_template.docx - 需求分析模板
12. assets/prd_template.docx - PRD模板
13. assets/competitive_analysis_template.csv - 竞品分析CSV模板

## 技能使用触发条件

当用户说以下类似话语时，自动触发本skill：
- "我有一个新产品方向，请协助我完成从需求分析到PRD的全流程"
- "帮我设计一个新产品，需要用户访谈和PRD"
- "创建产品PRD文档"
- "协助我进行产品设计"
- "新产品需求分析和PRD"

## 技能优势

✨ **全面性**：覆盖从用户研究到PRD的完整流程
✨ **结构化**：基于成熟的产品设计方法论
✨ **可执行**：提供可直接使用的脚本和模板
✨**易用性**：简单的命令行操作
✨ **专业性**：遵循行业最佳实践

## 注意事项

1. **Python环境**：确保已安装Python 3.x
2. **依赖库**：运行脚本前确保已安装必要的库（如缺少会自动安装）
3. **文件路径**：使用绝对路径避免找不到文件的问题
4. **数据备份**：定期备份outputs目录中的重要文件
5. **版本控制**：建议使用Git管理文档版本

## 问题反馈

如果遇到问题，请检查：
1. Python版本是否≥3.6
2. 文件路径是否正确
3. 输出目录是否有写入权限
4. 查看错误日志中的具体信息

## 许可

本技能基于MIT开源协议，可用于商业和个人项目。
