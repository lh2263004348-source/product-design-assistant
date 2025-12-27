#!/usr/bin/env python3
"""
Create competitive analysis Excel template
"""

import sys
try:
    from openpyxl import Workbook
    from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
    from openpyxl.utils import get_column_letter
except ImportError:
    print("Installing required packages...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "openpyxl"])
    from openpyxl import Workbook
    from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
    from openpyxl.utils import get_column_letter

def create_competitive_analysis_excel():
    """Create a competitive analysis Excel template"""

    wb = Workbook()

    # 删除默认创建的工作表
    wb.remove(wb.active)

    # 创建工作表1：基本信息
    ws1 = wb.create_sheet("基本信息", 0)
    ws1.append(["竞品分析基本信息"])
    ws1.append([""])
    ws1.append(["分析产品", "________"])
    ws1.append(["分析日期", "________"])
    ws1.append(["分析师", "________"])
    ws1.append([""])
    ws1.append(["竞品列表"])
    ws1.append(["序号", "竞品名称", "产品类型", "网址", "备注"])
    ws1.append([1, "竞品1", "直接竞品", "", ""])
    ws1.append([2, "竞品2", "直接竞品", "", ""])
    ws1.append([3, "竞品3", "间接竞品/标杆产品", "", ""])

    # 设置样式
    header_font = Font(bold=True, size=12)
    ws1['A1'].font = header_font
    ws1['A7'].font = header_font

    # 调整列宽
    for column in ['A', 'B', 'C', 'D', 'E']:
        if column == 'D':
            ws1.column_dimensions[column].width = 30
        else:
            ws1.column_dimensions[column].width = 20

    # 创建工作表2：战略层分析
    ws2 = wb.create_sheet("战略层分析", 1)

    # 战略层分析表头
    headers = ["分析维度", "权重", "竞品1", "竞品2", "竞品3", "备注"]
    ws2.append(headers)

    # 战略层分析内容
    rows = [
        ["产品定位", "20%", "", "", "", ""],
        ["价值主张", "20%", "", "", "", ""],
        ["目标用户", "20%", "", "", "", ""],
        ["商业模式", "20%", "", "", "", ""],
        ["竞争优势", "20%", "", "", "", ""],
        ["", "", "", "", "", ""],
        ["加权平均分", "", "=SUMPRODUCT(B2:B6,C2:C6)", "=SUMPRODUCT(B2:B6,D2:D6)", "=SUMPRODUCT(B2:B6,E2:E6)", ""]
    ]

    for row in rows:
        ws2.append(row)

    # 设置样式
    for cell in ws2[1]:
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center', vertical='center')

    # 调整列宽
    ws2.column_dimensions['A'].width = 25
    ws2.column_dimensions['B'].width = 10
    for col in ['C', 'D', 'E', 'F']:
        ws2.column_dimensions[col].width = 30

    # 创建工作表3：范围层分析
    ws3 = wb.create_sheet("范围层分析", 2)

    # 功能清单
    ws3.append(["功能模块", "权重", "竞品1", "竞品2", "竞品3", "备注", "优先级"])

    features = [
        ["核心功能1", "10%", "支持", "支持", "部分支持", "", "P0"],
        ["核心功能2", "10%", "支持", "部分支持", "支持", "", "P0"],
        ["核心功能3", "10%", "不支持", "支持", "支持", "", "P1"],
        ["辅助功能1", "5%", "支持", "不支持", "支持", "", "P1"],
        ["辅助功能2", "5%", "部分支持", "支持", "部分支持", "", "P2"],
    ]

    for row in features:
        ws3.append(row)

    # 设置样式
    for cell in ws3[1]:
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center', vertical='center')

    # 调整列宽
    ws3.column_dimensions['A'].width = 25
    ws3.column_dimensions['B'].width = 10
    for col in ['C', 'D', 'E']:
        ws3.column_dimensions[col].width = 15
    ws3.column_dimensions['F'].width = 30
    ws3.column_dimensions['G'].width = 15

    # 创建工作表4：结构层分析
    ws4 = wb.create_sheet("结构层分析", 3)

    ws4.append(["分析维度", "权重", "竞品1", "竞品2", "竞品3", "备注"])

    structure_analysis = [
        ["信息架构清晰度", "25%", "", "", "", ""],
        ["导航结构合理性", "25%", "", "", "", ""],
        ["用户流程效率", "25%", "", "", "", ""],
        ["交互设计质量", "25%", "", "", "", ""],
    ]

    for row in structure_analysis:
        ws4.append(row)

    # 设置样式
    for cell in ws4[1]:
        cell.font = header_font

    # 调整列宽
    ws4.column_dimensions['A'].width = 25
    ws4.column_dimensions['B'].width = 10
    for col in ['C', 'D', 'E']:
        ws4.column_dimensions[col].width = 15
    ws4.column_dimensions['F'].width = 30

    # 创建工作表5：框架层分析
    ws5 = wb.create_sheet("框架层分析", 4)

    ws5.append(["分析维度", "权重", "竞品1", "竞品2", "竞品3", "备注"])

    framework_analysis = [
        ["界面布局合理性", "20%", "", "", "", ""],
        ["视觉层次分明", "20%", "", "", "", ""],
        ["导航设计质量", "20%", "", "", "", ""],
        ["内容可读性", "20%", "", "", "", ""],
        ["一致性", "20%", "", "", "", ""],
    ]

    for row in framework_analysis:
        ws5.append(row)

    # 设置样式
    for cell in ws5[1]:
        cell.font = header_font

    # 调整列宽
    ws5.column_dimensions['A'].width = 25
    ws5.column_dimensions['B'].width = 10
    for col in ['C', 'D', 'E']:
        ws5.column_dimensions[col].width = 15
    ws5.column_dimensions['F'].width = 30

    # 创建工作表6：表现层分析
    ws6 = wb.create_sheet("表现层分析", 5)

    ws6.append(["分析维度", "权重", "竞品1", "竞品2", "竞品3", "备注"])

    presentation_analysis = [
        ["视觉美感", "25%", "", "", "", ""],
        ["色彩方案协调", "25%", "", "", "", ""],
        ["字体使用合理性", "25%", "", "", "", ""],
        ["情感体验", "25%", "", "", "", ""],
    ]

    for row in presentation_analysis:
        ws6.append(row)

    # 设置样式
    for cell in ws6[1]:
        cell.font = header_font

    # 调整列宽
    ws6.column_dimensions['A'].width = 25
    ws6.column_dimensions['B'].width = 10
    for col in ['C', 'D', 'E']:
        ws6.column_dimensions[col].width = 15
    ws6.column_dimensions['F'].width = 30

    # 创建工作表7：综合对比
    ws7 = wb.create_sheet("综合对比", 6)

    ws7.append([""])
    ws7.append(["竞品综合评分对比"])
    ws7.append([""])
    ws7.append(["分析层次", "权重", "竞品1", "竞品2", "竞品3"])

    comprehensive_scores = [
        ["战略层", "40%", "", "", ""],
        ["范围层", "30%", "", "", ""],
        ["结构层", "15%", "", "", ""],
        ["框架层", "10%", "", "", ""],
        ["表现层", "5%", "", "", ""],
        ["", "", "", "", ""],
        ["总分", "100%", "=SUMPRODUCT(B6:B10,C6:C10)", "=SUMPRODUCT(B6:B10,D6:D10)", "=SUMPRODUCT(B6:B10,E6:E10)"],
    ]

    for row in comprehensive_scores:
        ws7.append(row)

    # 设置样式
    ws7['B2'].font = header_font
    ws7['B2'].alignment = Alignment(horizontal='center')
    for cell in ws7[4]:
        cell.font = header_font

    # 调整列宽
    ws7.column_dimensions['A'].width = 20
    ws7.column_dimensions['B'].width = 15
    for col in ['C', 'D', 'E']:
        ws7.column_dimensions[col].width = 15

    # 保护工作表
    for ws in [ws1, ws2, ws3, ws4, ws5, ws6, ws7]:
        ws.protection.sheet = True

    return wb

if __name__ == "__main__":
    try:
        print("正在创建竞品分析Excel模板...")
        workbook = create_competitive_analysis_excel()

        # 保存文件
        output_file = "competitive_analysis_template.xlsx"
        workbook.save(output_file)

        print(f"模板创建成功：{output_file}")
        print("\n模板包含以下工作表：")
        print("1. 基本信息 - 填写产品信息和竞品列表")
        print("2. 战略层分析 - 基于用户体验五要素的战略分析")
        print("3. 范围层分析 - 功能清单对比")
        print("4. 结构层分析 - 信息架构和交互设计对比")
        print("5. 框架层分析 - 界面布局和导航对比")
        print("6. 表现层分析 - 视觉设计和品牌表现对比")
        print("7. 综合对比 - 总体评分对比")
        print("\n评分标准：")
        print("5分 - 优秀，行业领先")
        print("4分 - 良好，满足需求")
        print("3分 - 一般，有待改进")
        print("2分 - 较差，存在明显问题")
        print("1分 - 很差，严重影响体验")

    except Exception as e:
        print(f"创建模板时出错: {str(e)}")
        import traceback
        traceback.print_exc()

