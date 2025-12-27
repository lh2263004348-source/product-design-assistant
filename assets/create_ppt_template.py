#!/usr/bin/env python3
"""
Create a PowerPoint template for wireframe design
"""

import sys
try:
    from pptx import Presentation
    from pptx.util import Inches
    from pptx.enum.shapes import MSO_SHAPE
    from pptx.enum.text import PP_ALIGN
    from pptx.dml.color import RGBColor
except ImportError:
    print("Installing python-pptx...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "python-pptx"])
    from pptx import Presentation
    from pptx.util import Inches
    from pptx.enum.shapes import MSO_SHAPE
    from pptx.enum.text import PP_ALIGN
    from pptx.dml.color import RGBColor

def create_wireframe_template():
    """Create a PowerPoint wireframe template"""

    prs = Presentation()

    # 设置幻灯片尺寸为16:9
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)

    # 第1页：封面
    slide1 = prs.slides.add_slide(prs.slide_layouts[6])  # 空白布局

    # 标题
    title_box = slide1.shapes.add_textbox(Inches(1), Inches(2), Inches(11.33), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "用户流程图与线框图设计文档"
    title_frame.paragraphs[0].font.size = Inches(0.3)
    title_frame.paragraphs[0].font.bold = True
    title_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    # 副标题
    subtitle_box = slide1.shapes.add_textbox(Inches(1), Inches(3.5), Inches(11.33), Inches(0.5))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = "产品名称：__________"
    subtitle_frame.paragraphs[0].font.size = Inches(0.2)
    subtitle_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    # 第2页：用户流程图示例
    slide2 = prs.slides.add_slide(prs.slide_layouts[6])

    # 标题
    title_box = slide2.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(12.33), Inches(0.5))
    title_frame = title_box.text_frame
    title_frame.text = "示例：用户注册流程图"
    title_frame.paragraphs[0].font.size = Inches(0.25)
    title_frame.paragraphs[0].font.bold = True

    # 流程节点
    # 开始
    start = slide2.shapes.add_shape(MSO_SHAPE.OVAL, Inches(1), Inches(1.5), Inches(1.5), Inches(0.8))
    start.fill.background()
    start.line.color.rgb = RGBColor(0, 0, 0)
    start.text_frame.text = "开始"

    # 步骤1
    step1 = slide2.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(3), Inches(1.5), Inches(2), Inches(0.8))
    step1.fill.background()
    step1.line.color.rgb = RGBColor(0, 0, 0)
    step1.text_frame.text = "访问注册页面\n输入手机号"

    # 步骤2
    step2 = slide2.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6), Inches(1.5), Inches(2), Inches(0.8))
    step2.fill.background()
    step2.line.color.rgb = RGBColor(0, 0, 0)
    step2.text_frame.text = "获取验证码\n设置密码"

    # 步骤3
    step3 = slide2.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(9), Inches(1.5), Inches(2), Inches(0.8))
    step3.fill.background()
    step3.line.color.rgb = RGBColor(0, 0, 0)
    step3.text_frame.text = "提交注册\n系统验证"

    # 结束
    end = slide2.shapes.add_shape(MSO_SHAPE.OVAL, Inches(6), Inches(3), Inches(1.5), Inches(0.8))
    end.fill.background()
    end.line.color.rgb = RGBColor(0, 0, 0)
    end.text_frame.text = "注册成功"

    # 第3页：线框图示例 - 登录页
    slide3 = prs.slides.add_slide(prs.slide_layouts[6])

    # 标题
    title_box = slide3.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(12.33), Inches(0.5))
    title_frame = title_box.text_frame
    title_frame.text = "示例：登录页线框图"
    title_frame.paragraphs[0].font.size = Inches(0.25)
    title_frame.paragraphs[0].font.bold = True

    # Logo区域
    logo = slide3.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6), Inches(0.8), Inches(1.5), Inches(0.5))
    logo.fill.background()
    logo.line.color.rgb = RGBColor(0, 0, 0)
    logo.text_frame.text = "LOGO"

    # 登录表单容器
    form = slide3.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(4.5), Inches(2), Inches(4), Inches(4))
    form.fill.background()
    form.line.color.rgb = RGBColor(0, 0, 0)

    # 标题
    form_title = slide3.shapes.add_textbox(Inches(5.5), Inches(2.3), Inches(2), Inches(0.4))
    form_title_frame = form_title.text_frame
    form_title_frame.text = "用户登录"
    form_title_frame.paragraphs[0].font.size = Inches(0.2)
    form_title_frame.paragraphs[0].font.bold = True

    # 手机号输入框
    phone_label = slide3.shapes.add_textbox(Inches(5), Inches(3), Inches(1.5), Inches(0.3))
    phone_label_frame = phone_label.text_frame
    phone_label_frame.text = "手机号："

    phone_input = slide3.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.5), Inches(3), Inches(1.5), Inches(0.4))
    phone_input.fill.background()
    phone_input.line.color.rgb = RGBColor(128, 128, 128)
    phone_input.text_frame.text = "请输入手机号"

    # 密码输入框
    pwd_label = slide3.shapes.add_textbox(Inches(5), Inches(3.8), Inches(1.5), Inches(0.3))
    pwd_label_frame = pwd_label.text_frame
    pwd_label_frame.text = "密码："

    pwd_input = slide3.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.5), Inches(3.8), Inches(1.5), Inches(0.4))
    pwd_input.fill.background()
    pwd_input.line.color.rgb = RGBColor(128, 128, 128)
    pwd_input.text_frame.text = "请输入密码"

    # 登录按钮
    login_btn = slide3.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.5), Inches(4.6), Inches(2), Inches(0.5))
    login_btn.fill.solid()
    login_btn.fill.fore_color.rgb = RGBColor(52, 152, 219)
    login_btn.text_frame.text = "登录"
    login_btn.text_frame.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)

    # 忘记密码链接
    forgot_link = slide3.shapes.add_textbox(Inches(6.5), Inches(5.3), Inches(1.5), Inches(0.3))
    forgot_link_frame = forgot_link.text_frame
    forgot_link_frame.text = "忘记密码？"
    forgot_link_frame.paragraphs[0].font.color.rgb = RGBColor(52, 152, 219)

    # 第4页：线框图示例 - 主页
    slide4 = prs.slides.add_slide(prs.slide_layouts[6])

    # 标题
    title_box = slide4.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(12.33), Inches(0.5))
    title_frame = title_box.text_frame
    title_frame.text = "示例：主页线框图"
    title_frame.paragraphs[0].font.size = Inches(0.25)
    title_frame.paragraphs[0].font.bold = True

    # 顶部导航
    nav_bar = slide4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(1), Inches(12.33), Inches(0.8))
    nav_bar.fill.background()
    nav_bar.line.color.rgb = RGBColor(0, 0, 0)
    nav_bar.text_frame.text = "  LOGO  |  导航菜单1  |  导航菜单2  |  导航菜单3  |  用户头像"

    # 搜索框
    search_box = slide4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(8), Inches(1.2), Inches(3), Inches(0.4))
    search_box.fill.background()
    search_box.line.color.rgb = RGBColor(128, 128, 128)
    search_box.text_frame.text = "  搜索..."

    # 主要内容区域
    sidebar = slide4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(2), Inches(2.5), Inches(5))
    sidebar.fill.background()
    sidebar.line.color.rgb = RGBColor(0, 0, 0)
    sidebar.text_frame.text = "侧边栏\n\n筛选选项\n□ 选项1\n□ 选项2\n□ 选项3"

    # 内容网格
    for i in range(3):
        for j in range(3):
            x = Inches(3.5 + j * 2.8)
            y = Inches(2 + i * 1.6)
            card = slide4.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, Inches(2.5), Inches(1.4))
            card.fill.background()
            card.line.color.rgb = RGBColor(204, 204, 204)
            card.text_frame.text = f"内容卡片{i*3 + j + 1}\n\n[标题]\n[描述]"

    # 第5页：模板说明
    slide5 = prs.slides.add_slide(prs.slide_layouts[6])

    # 标题
    title_box = slide5.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(12.33), Inches(0.5))
    title_frame = title_box.text_frame
    title_frame.text = "线框图设计模板使用说明"
    title_frame.paragraphs[0].font.size = Inches(0.25)
    title_frame.paragraphs[0].font.bold = True

    # 说明内容
    content_box = slide5.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.33), Inches(5))
    content_frame = content_box.text_frame
    content_text = """1. 使用说明
   • 复制前面的示例幻灯片作为模板
   • 使用形状工具绘制线框图组件
   • 保持简洁，关注布局而非视觉细节

2. 常用组件
   • 按钮：矩形，灰色边框
   • 输入框：矩形，灰色背景
   • 文本：文本框
   • 图片：矩形，灰色填充

3. 标注规范
   • 使用文本框添加标注说明
   • 保持一致的命名规则
   • 用颜色区分交互状态（可选）

4. 页面类型
   • 登录/注册页
   • 首页/ Dashboard
   • 列表页/详情页
   • 表单页
   • 设置页

5. 流程图绘制
   • 使用形状表示流程节点
   • 使用箭头连接各步骤
   • 标注关键决策点
"""
    content_frame.text = content_text

    return prs

if __name__ == "__main__":
    try:
        print("正在创建线框图PPT模板...")
        presentation = create_wireframe_template()

        # 保存文件
        output_file = "design_wireframe_template.pptx"
        presentation.save(output_file)

        print(f"✅ PPT模板创建成功：{output_file}")
        print("\n模板包含：")
        print("✓ 封面页")
        print("✓ 用户流程图示例")
        print("✓ 登录页线框图示例")
        print("✓ 主页线框图示例")
        print("✓ 使用说明页")

    except Exception as e:
        print(f"❌ 创建模板时出错: {str(e)}")
        import traceback
        traceback.print_exc()
