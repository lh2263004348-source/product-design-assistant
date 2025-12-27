const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, HeadingLevel} = require('docx');
const fs = require('fs');

// 创建访谈记录模板
function createInterviewTemplate() {
  const doc = new Document({
    sections: [{
      properties: {},
      children: [
        new Paragraph({
          text: "用户访谈记录",
          heading: HeadingLevel.HEADING_1,
        }),
        new Paragraph({
          text: "",
        }),
        new Paragraph({
          text: "基本信息",
          heading: HeadingLevel.HEADING_2,
        }),
        new Paragraph({
          text: "访谈日期： ________",
        }),
        new Paragraph({
          text: "访谈时间： ________",
        }),
        new Paragraph({
          text: "受访者姓名： ________",
        }),
        new Paragraph({
          text: "受访者职位/角色： ________",
        }),
        new Paragraph({
          text: "产品使用经验： □ 专家 □ 熟练 □ 初级 □ 新手",
        }),
        new Paragraph({
          text: "使用频率： ________",
        }),
        new Paragraph({
          text: "访谈人员： ________",
        }),
        new Paragraph({
          text: "访谈地点： ________",
        }),
        new Paragraph({
          text: "",
        }),
        new Paragraph({
          text: "访谈内容",
          heading: HeadingLevel.HEADING_2,
        }),
        new Paragraph({
          text: "一、用户痛点",
          heading: HeadingLevel.HEADING_3,
        }),
        new Paragraph({
          text: "1. 目前遇到的最大挑战：",
        }),
        new Paragraph({
          text: "   [记录用户原话]",
        }),
        new Paragraph({
          text: "2. 痛点发生的频率：",
        }),
        new Paragraph({
          text: "   □ 每天  □ 每周几次  □ 每月几次  □ 偶尔",
        }),
        new Paragraph({
          text: "3. 对工作效率的影响：",
        }),
        new Paragraph({
          text: "   □ 很大  □ 中等  □ 较小  □ 几乎没有",
        }),
        new Paragraph({
          text: "",
        }),
        new Paragraph({
          text: "二、使用场景",
          heading: HeadingLevel.HEADING_3,
        }),
        new Paragraph({
          text: "1. 典型使用场景描述：",
        }),
        new Paragraph({
          text: "   [详细描述]",
        }),
        new Paragraph({
          text: "2. 使用时间：",
        }),
        new Paragraph({
          text: "   □ 工作时间  □ 休息时间  □ 随时",
        }),
        new Paragraph({
          text: "3. 使用环境：",
        }),
        new Paragraph({
          text: "   □ 办公室  □ 家里  □ 移动中",
        }),
        new Paragraph({
          text: "",
        }),
        new Paragraph({
          text: "三、功能期望",
          heading: HeadingLevel.HEADING_3,
        }),
        new Paragraph({
          text: "1. 最希望的功能：",
        }),
        new Paragraph({
          text: "   [用户需求排序]",
        }),
        new Paragraph({
          text: "2. 功能重要性排序：",
        }),
        new Paragraph({
          text: "   1. [最重要]",
        }),
        new Paragraph({
          text: "   2. [次重要]",
        }),
        new Paragraph({
          text: "   3. [一般重要]",
        }),
        new Paragraph({
          text: "",
        }),
        new Paragraph({
          text: "四、工作流程",
          heading: HeadingLevel.HEADING_3,
        }),
        new Paragraph({
          text: "1. 当前工作流程：",
        }),
        new Paragraph({
          text: "   [详细步骤描述]",
        }),
        new Paragraph({
          text: "2. 最耗时/困难的步骤：",
        }),
        new Paragraph({
          text: "   [标注具体步骤]",
        }),
        new Paragraph({
          text: "   [记录提及的工具、方法]",
        }),
      ]
    }]
  });

  return Packer.toBuffer(doc);
}

// 创建需求分析模板
function createRequirementsAnalysisTemplate() {
  const doc = new Document({
    sections: [{
      properties: {},
      children: [
        new Paragraph({
          text: "需求分析报告",
          heading: HeadingLevel.HEADING_1,
        }),
        new Paragraph({
          text: "",
        }),
        new Paragraph({
          text: "一、背景分析",
          heading: HeadingLevel.HEADING_2,
        }),
        new Paragraph({
          text: "1.1 市场现状和趋势",
        }),
        new Paragraph({
          text: "    [描述市场规模、增长率、发展趋势]",
        }),
        new Paragraph({
          text: "",
        }),
        new Paragraph({
          text: "1.2 业务机会和挑战",
        }),
        new Paragraph({
          text: "    [描述存在的问题、机会]",
        }),
        new Paragraph({
          text: "",
        }),
        new Paragraph({
          text: "二、用户分析",
          heading: HeadingLevel.HEADING_2,
        }),
        new Paragraph({
          text: "2.1 目标用户群体",
        }),
        new Paragraph({
          text: "    [描述用户分类、特征]",
        }),
        new Paragraph({
          text: "",
        }),
        new Paragraph({
          text: "2.2 用户角色和职责",
        }),
        new Paragraph({
          text: "    [描述不同角色的使用场景]",
        }),
        new Paragraph({
          text: "",
        }),
        new Paragraph({
          text: "三、痛点分析",
          heading: HeadingLevel.HEADING_2,
        }),
        new Paragraph({
          text: "3.1 主要痛点列表",
        }),
        new Paragraph({
          text: "    ① [痛点1描述] - 影响程度：高 - 频率：频繁",
        }),
        new Paragraph({
          text: "    ② [痛点2描述] - 影响程度：中 - 频率：偶尔",
        }),
        new Paragraph({
          text: "",
        }),
        new Paragraph({
          text: "3.2 痛点优先级",
        }),
        new Paragraph({
          text: "    P0（紧急）: [高影响×高频]",
        }),
        new Paragraph({
          text: "    P1（重要）: [高影响×低频 或 中影响×高频]",
        }),
        new Paragraph({
          text: "    P2（一般）: [其他情况]",
        }),
        new Paragraph({
          text: "",
        }),
        new Paragraph({
          text: "四、价值分析",
          heading: HeadingLevel.HEADING_2,
        }),
        new Paragraph({
          text: "4.1 用户价值",
        }),
        new Paragraph({
          text: "    效率提升：[具体量化指标]",
        }),
        new Paragraph({
          text: "    体验改善：[具体描述]",
        }),
        new Paragraph({
          text: "    成本降低：[具体数值]",
        }),
        new Paragraph({
          text: "",
        }),
        new Paragraph({
          text: "4.2 商业价值",
        }),
        new Paragraph({
          text: "    市场机会：[市场规模和增长预期]",
        }),
        new Paragraph({
          text: "    竞争优势：[差异化优势]",
        }),
        new Paragraph({
          text: "    商业回报：[预期收入/ROI]",
        }),
        new Paragraph({
          text: "",
        }),
        new Paragraph({
          text: "五、目标分析",
          heading: HeadingLevel.HEADING_2,
        }),
        new Paragraph({
          text: "5.1 短期目标（3个月）",
        }),
        new Paragraph({
          text: "    ① 完成核心功能MVP开发",
        }),
        new Paragraph({
          text: "    ② 获得1000个种子用户",
        }),
        new Paragraph({
          text: "    ③ 用户激活率达到70%",
        }),
        new Paragraph({
          text: "",
        }),
        new Paragraph({
          text: "六、数据指标",
          heading: HeadingLevel.HEADING_2,
        }),
        new Paragraph({
          text: "6.1 核心KPI",
        }),
        new Paragraph({
          text: "    • 用户指标：DAU/MAU、留存率",
        }),
        new Paragraph({
          text: "    • 功能指标：核心功能使用率",
        }),
        new Paragraph({
          text: "    • 业务指标：转化率、收入",
        }),
        new Paragraph({
          text: "",
        }),
        new Paragraph({
          text: "6.2 数据收集方式",
        }),
        new Paragraph({
          text: "    • 埋点方案：描述具体方案",
        }),
        new Paragraph({
          text: "    • 数据来源：用户行为/业务数据",
        }),
        new Paragraph({
          text: "    • 分析工具：使用工具说明",
        }),
      ]
    }]
  });

  return Packer.toBuffer(doc);
}

// 创建PRD模板
function createPRDTemplate() {
  const doc = new Document({
    sections: [{
      properties: {},
      children: [
        new Paragraph({
          text: "产品需求文档 (PRD)",
          heading: HeadingLevel.HEADING_1,
        }),
        new Paragraph({
          text: "产品名称：________________",
        }),
        new Paragraph({
          text: "文档版本：v1.0",
        }),
        new Paragraph({
          text: "编写日期：________________",
        }),
        new Paragraph({
          text: "产品负责人：________________",
        }),
        new Paragraph({
          text: "",
        }),
        new Paragraph({
          text: "一、产品概述",
          heading: HeadingLevel.HEADING_2,
        }),
        new Paragraph({
          text: "1.1 产品愿景",
        }),
        new Paragraph({
          text: "   [产品致力于解决什么问题]",
        }),
        new Paragraph({
          text: "",
        }),
        new Paragraph({
          text: "1.2 产品目标",
        }),
        new Paragraph({
          text: "   短期目标（3个月）：____________",
        }),
        new Paragraph({
          text: "   中期目标（6个月）：____________",
        }),
        new Paragraph({
          text: "   长期目标（12个月）：____________",
        }),
        new Paragraph({
          text: "",
        }),
        new Paragraph({
          text: "二、目标用户",
          heading: HeadingLevel.HEADING_2,
        }),
        new Paragraph({
          text: "2.1 用户画像",
        }),
        new Paragraph({
          text: "   • 年龄：____________",
        }),
        new Paragraph({
          text: "   • 职业：____________",
        }),
        new Paragraph({
          text: "   • 使用场景：____________",
        }),
        new Paragraph({
          text: "",
        }),
        new Paragraph({
          text: "三、功能需求",
          heading: HeadingLevel.HEADING_2,
        }),
        new Paragraph({
          text: "3.1 功能清单",
        }),
        new Paragraph({
          text: "   ✅ 核心功能1：________________",
        }),
        new Paragraph({
          text: "   ✅ 核心功能2：________________",
        }),
        new Paragraph({
          text: "   ⏳ 次要功能1：________________",
        }),
        new Paragraph({
          text: "",
        }),
        new Paragraph({
          text: "四、非功能需求",
          heading: HeadingLevel.HEADING_2,
        }),
        new Paragraph({
          text: "4.1 性能要求",
        }),
        new Paragraph({
          text: "   • 响应时间：≤3秒",
        }),
        new Paragraph({
          text: "   • 支持并发用户：10,000+",
        }),
      ]
    }]
  });

  return Packer.toBuffer(doc);
}

// 生成所有模板
async function generateAllTemplates() {
  try {
    console.log("创建访谈记录模板...");
    const interviewBuffer = await createInterviewTemplate();
    fs.writeFileSync("interview_template.docx", interviewBuffer);

    console.log("创建需求分析模板...");
    const analysisBuffer = await createRequirementsAnalysisTemplate();
    fs.writeFileSync("requirements_analysis_template.docx", analysisBuffer);

    console.log("创建PRD模板...");
    const prdBuffer = await createPRDTemplate();
    fs.writeFileSync("prd_template.docx", prdBuffer);

    console.log("所有模板创建完成！");
  } catch (error) {
    console.error("创建模板时出错:", error);
  }
}

generateAllTemplates();
