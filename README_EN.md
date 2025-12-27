# Product Design Assistant Skill

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Claude Code](https://img.shields.io/badge/Claude-Code-blue)](https://claude.com/claude-code)

A comprehensive product design workflow assistant for Claude Code that guides users through the entire product design process from user interviews to PRD generation.

## Features

- Automated user interview question generation
- Structured requirement analysis framework
- Competitive analysis using Five Elements framework
- Product design deliverables (user flows, wireframes, architecture)
- Comprehensive PRD document generation
- Ready-to-use templates and scripts

## Project Structure

```
product-design-assistant/
├── SKILL.md                                      # Main skill file
├── README.md                                     # This file
├── scripts/                                      # Python automation scripts
│   ├── generate_interview_questions.py          # Interview question generator
│   ├── analyze_requirements.py                  # Requirement analysis tool
│   └── generate_prd_outline.py                  # PRD outline generator
├── references/                                   # Reference documentation
│   ├── interview_guide.md                       # Interview techniques guide
│   ├── requirements_analysis_framework.md      # Analysis methodology
│   ├── competitive_analysis_framework.md       # Five Elements framework
│   ├── design_principles.md                     # Design principles
│   └── prd_template_guide.md                    # PRD writing guide
└── assets/                                       # Template files
    ├── interview_template.docx                  # Interview records template
    ├── requirements_analysis_template.docx      # Requirement analysis template
    ├── competitive_analysis_template.csv        # Competitive analysis template
    ├── prd_template.docx                        # PRD template
    ├── create_ppt_template.py                   # PPT template generator
    └── create_competitive_analysis.excel.py     # Excel template generator
```

## Workflow Overview

This skill guides users through 5 key phases:

### Phase 1: User Interviews
Generate customized interview questions based on product domain and target users.

**Usage:**
```bash
cd scripts
python generate_interview_questions.py \
  --domain "Smart Home App" \
  --users "25-40 young families" \
  --type b2c \
  --output ../outputs/interview_questions.txt
```

### Phase 2: Requirement Analysis
Transform business needs into structured product requirements using a 6-dimension framework.

**Usage:**
```bash
cd scripts
python analyze_requirements.py \
  --domain "Smart Home App" \
  --output ../outputs/requirements_analysis.md
```

### Phase 3: Competitive Analysis
Analyze 3 competitors using the User Experience Five Elements framework.

**Template:** Use `assets/competitive_analysis_template.csv` in Excel

### Phase 4: Product Design
Create user flows, wireframes, and function architecture diagrams.

### Phase 5: PRD Generation
Generate comprehensive Product Requirements Document.

**Usage:**
```bash
cd scripts
python generate_prd_outline.py \
  --name "Smart Home App" \
  --output ../outputs/prd_outline.md
```

## Installation

1. Clone this repository
2. Ensure Python 3.6+ is installed
3. Install required dependencies:
```bash
pip install python-docx openpyxl
```

## Usage with Claude Code

When you say things like:
- "I have a new product direction, help me create a PRD"
- "Help me design a product"
- "Assist me with product design from start to finish"

Claude Code will automatically activate this skill and guide you through the complete workflow.

## Key Principles

1. **User-Centered**: Start with understanding real user needs
2. **Data-Driven**: Use metrics to validate requirements
3. **Iterative**: Each phase informs the next
4. **Comprehensive**: Cover functional and non-functional requirements
5. **Actionable**: Deliverables ready for development teams

## Templates

All phases have corresponding templates in the `assets/` directory:
- `interview_template.docx` - User interview records
- `requirements_analysis_template.docx` - Structured requirement analysis
- `competitive_analysis_template.csv` - Five Elements competitive analysis
- `prd_template.docx` - Comprehensive PRD structure
- `create_ppt_template.py` - Design wireframing template generator

## Outputs

Generate output files in the `outputs/` directory:
```
outputs/
├── interview_questions.txt          # Interview question list
├── interview_records/                 # Interview records
├── requirements_analysis.md          # Requirement analysis report
├── competitive_analysis.csv          # Competitive analysis spreadsheet
├── prd_outline.md                    # PRD outline
└── prd_documents/                     # Final PRD documents
```

## Requirements

- Python 3.6 or higher
- python-docx (for Word template generation)
- openpyxl (for Excel file handling)

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues and questions, please open an issue on GitHub.

## Acknowledgments

Built for use with [Claude Code](https://claude.com/claude-code)

---

**Note**: This skill is designed to be used with Claude Code. Make sure to install it in your Claude Code skills directory.
