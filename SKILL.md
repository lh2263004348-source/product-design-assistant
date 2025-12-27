---
name: product-design-assistant
description: Comprehensive product design workflow assistant that guides users through the entire product design process from user interviews to PRD generation. Use this skill when users need to design a new product direction and require assistance with user interviews, requirement analysis, competitive analysis, product design, and PRD documentation. Triggers when users say things like "I have a new product direction", "Help me design a product", "Create a PRD", or "Assist me with product design from start to finish".
---

# Product Design Assistant

A comprehensive skill for guiding users through the complete product design workflow, from initial user research to final PRD documentation.

## Core Workflow

This skill guides users through 5 key phases of product design:

1. **User Interviews** - Conduct structured face-to-face interviews
2. **Requirement Analysis** - Transform business needs into product requirements
3. **Competitive Analysis** - Analyze 3 competitors using the Five Elements framework
4. **Product Design** - Create user flows, wireframes, and architecture diagrams
5. **PRD Generation** - Develop comprehensive Product Requirements Document

## Workflow Overview

### Phase 1: User Interviews

**Purpose**: Gather deep insights about user pain points, scenarios, expectations, and workflows.

**Key Areas to Cover**:
- User pain points and challenges
- Current usage scenarios
- Desired features and expectations
- Typical workflow patterns

**Deliverable**: Interview records document using the template in `assets/interview_template.docx`

**Script Usage**: Use `scripts/generate_interview_questions.py` to generate customized interview questions based on product domain.

### Phase 2: Requirement Analysis

**Purpose**: Systematically analyze and transform business requirements into product requirements.

**Analysis Framework** (6 dimensions):
1. **Background** - Business context and market environment
2. **Users** - Target user personas and characteristics
3. **Pain Points** - Core problems to solve
4. **Value** - User value and business value
5. **Goals** - Product objectives and success metrics
6. **Data** - Key metrics and measurement approaches

**Deliverable**: Requirement analysis document using template in `assets/requirements_analysis_template.docx`

**Reference**: See `references/requirements_analysis_framework.md` for detailed methodology.

### Phase 3: Competitive Analysis

**Purpose**: Analyze 3 key competitors using the User Experience Five Elements framework.

**Analysis Dimensions**:
1. **Strategic Layer** - Product positioning and target users
2. **Scope Layer** - Feature scope and functional modules
3. **Structural Layer** - Information architecture and interaction design
4. **Framework Layer** - Interface layout and navigation
5. **Presentation Layer** - Visual design and user experience

**Deliverable**: Competitive analysis report using template in `assets/competitive_analysis_template.xlsx`

**Reference**: See `references/competitive_analysis_framework.md` for detailed framework guidance.

### Phase 4: Product Design

**Purpose**: Create foundational design deliverables for product development.

**Key Deliverables**:
1. **User Flow Diagrams** - Visualize user journey and key workflows
2. **Wireframes** - Low-fidelity interface sketches
3. **Function Architecture Diagram** - System component relationships

**Template**: Use `assets/design_wireframe_template.pptx` for wireframing and flow diagrams.

**Reference**: See `references/design_principles.md` for design methodology.

### Phase 5: PRD Generation

**Purpose**: Create comprehensive Product Requirements Document for development team.

**PRD Structure**:
1. **Product Overview** - Product vision, objectives, positioning
2. **Target Users** - Detailed user personas and use cases
3. **Functional Requirements** - Detailed feature specifications
4. **Non-functional Requirements** - Performance, security, scalability requirements

**Deliverable**: PRD document using template in `assets/prd_template.docx`

**Script**: Use `scripts/generate_prd_outline.py` to automatically generate PRD structure based on previous phase outputs.

## Using This Skill

### When User Says: "I have a new product direction, help me create a PRD"

Follow this workflow:

1. **Acknowledge and Clarify**: Confirm product direction and ask clarifying questions
2. **Phase 1 - User Interviews**:
   - Use script to generate interview questions
   - Guide user through 3-5 face-to-face interviews
   - Document findings using interview template
3. **Phase 2 - Requirement Analysis**:
   - Apply 6-dimension analysis framework
   - Transform insights into structured requirements
   - Create requirement analysis document
4. **Phase 3 - Competitive Analysis**:
   - Identify 3 key competitors
   - Analyze using Five Elements framework
   - Complete competitive analysis template
5. **Phase 4 - Product Design**:
   - Create user flow diagrams
   - Develop wireframes
   - Design function architecture
6. **Phase 5 - PRD Generation**:
   - Compile all previous outputs
   - Use PRD template to create final document
   - Review with user for completeness

### Quick Start Templates

All phases have corresponding templates in the `assets/` directory:
- `interview_template.docx` - User interview records
- `requirements_analysis_template.docx` - Structured requirement analysis
- `competitive_analysis_template.xlsx` - Five Elements competitive analysis
- `prd_template.docx` - Comprehensive PRD structure
- `design_wireframe_template.pptx` - Wireframes and flow diagrams

### Key Principles

1. **User-Centered**: Always start with understanding real user needs
2. **Data-Driven**: Use metrics to validate requirements and measure success
3. **Iterative**: Each phase informs and refines the next
4. **Comprehensive**: Cover both functional and non-functional requirements
5. **Actionable**: Deliverables should be ready for development team

## File Reference Guide

### Scripts
- `scripts/generate_interview_questions.py` - Generate customized interview questions by product domain
- `scripts/analyze_requirements.py` - Analyze interview data and generate requirement framework
- `scripts/generate_prd_outline.py` - Auto-generate PRD structure from previous deliverables

### References (Read as Needed)
- `interview_guide.md` - Detailed interview techniques and best practices
- `requirements_analysis_framework.md` - In-depth analysis methodologies
- `competitive_analysis_framework.md` - Five Elements framework details
- `design_principles.md` - Product design methodologies
- `prd_template_guide.md` - PRD writing guidelines and examples

### Assets
- `interview_template.docx` - User interview recording template
- `requirements_analysis_template.docx` - Requirement analysis document template
- `competitive_analysis_template.xlsx` - Competitive analysis spreadsheet
- `prd_template.docx` - Product Requirements Document template
- `design_wireframe_template.pptx` - Design wireframing template

## Workflow Optimization Tips

### For Efficient User Interviews:
- Prepare 5-7 questions per interview session
- Record audio with permission for accurate documentation
- Focus on specific examples from user's actual experience
- Ask "why" to understand root causes

### For Effective Competitive Analysis:
- Select direct competitors (same target users) and indirect competitors (same problem, different solution)
- Use product personally for authentic evaluation
- Document specific examples, not just general impressions
- Focus on learning, not just comparing

### For Comprehensive PRD Writing:
- Start with clear product objectives and success metrics
- Include user stories for each major feature
- Define both happy path and edge cases
- Review with both business stakeholders and technical team
