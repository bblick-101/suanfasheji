import re
import os
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE

def markdown_to_docx(markdown_path, docx_path):
    with open(markdown_path, 'r', encoding='utf-8') as f:
        content = f.read()

    doc = Document()

    lines = content.split('\n')
    i = 0
    in_code_block = False
    code_block_content = []
    md_dir = os.path.dirname(markdown_path)

    while i < len(lines):
        line = lines[i]

        if line.strip().startswith('```'):
            if not in_code_block:
                in_code_block = True
                code_block_content = []
            else:
                code_para = doc.add_paragraph()
                code_run = code_para.add_run('\n'.join(code_block_content))
                code_run.font.name = 'Courier New'
                code_run.font.size = Pt(10)
                code_para.paragraph_format.left_indent = Inches(0.5)
                in_code_block = False
            i += 1
            continue

        if in_code_block:
            code_block_content.append(line)
            i += 1
            continue

        img_match = re.match(r'!\[(.+?)\]\((.+?)\)', line)
        if img_match:
            img_path = img_match.group(2)
            img_alt = img_match.group(1)
            
            if not os.path.isabs(img_path):
                img_path = os.path.join(md_dir, img_path)
            
            if os.path.exists(img_path):
                para = doc.add_paragraph()
                run = para.add_run()
                run.add_picture(img_path, width=Inches(5.0))
                para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                
                caption_para = doc.add_paragraph()
                caption_run = caption_para.add_run(img_alt)
                caption_run.font.size = Pt(10)
                caption_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                para = doc.add_paragraph(f"[图片未找到: {img_path}]")
            i += 1
            continue

        if line.startswith('# '):
            heading = doc.add_heading(line[2:], level=1)
        elif line.startswith('## '):
            heading = doc.add_heading(line[3:], level=2)
        elif line.startswith('### '):
            heading = doc.add_heading(line[4:], level=3)
        elif line.startswith('#### '):
            heading = doc.add_heading(line[5:], level=4)
        elif line.startswith('- ') or line.startswith('* '):
            para = doc.add_paragraph(style='List Bullet')
            para.add_run(line[2:])
        elif re.match(r'^\d+\. ', line):
            match = re.match(r'^(\d+)\. (.*)', line)
            if match:
                para = doc.add_paragraph(style='List Number')
                para.add_run(match.group(2))
        elif line.strip().startswith('|'):
            table_lines = [line]
            while i + 1 < len(lines) and lines[i + 1].strip().startswith('|'):
                i += 1
                table_lines.append(lines[i])

            headers = [cell.strip() for cell in table_lines[0].split('|')[1:-1]]

            table = doc.add_table(rows=1, cols=len(headers))
            table.style = 'Table Grid'
            hdr_cells = table.rows[0].cells
            for j, header in enumerate(headers):
                hdr_cells[j].text = header
                for paragraph in hdr_cells[j].paragraphs:
                    for run in paragraph.runs:
                        run.font.bold = True

            if len(table_lines) > 2:
                for row_data in table_lines[2:]:
                    cells = [cell.strip() for cell in row_data.split('|')[1:-1]]
                    row = table.add_row()
                    for j, cell_text in enumerate(cells):
                        row.cells[j].text = cell_text

            doc.add_paragraph()
        elif line.startswith('**') and line.endswith('**'):
            para = doc.add_paragraph()
            run = para.add_run(line.replace('**', ''))
            run.bold = True
        elif line.strip() == '---':
            pass
        elif line.strip() == '':
            pass
        else:
            para = doc.add_paragraph()
            para.add_run(process_inline_formatting(line))

        i += 1

    doc.save(docx_path)
    print(f"转换完成！文件已保存至: {docx_path}")

def process_inline_formatting(text):
    text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
    text = re.sub(r'\*(.+?)\*', r'\1', text)
    text = re.sub(r'`(.+?)`', r'\1', text)
    return text

def main():
    print("=" * 50)
    print("Markdown 转 Word 转换器")
    print("=" * 50)

    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_dir = os.path.dirname(script_dir)

    default_md = os.path.join(project_dir, "实验报告初稿.md")
    default_docx = os.path.join(project_dir, "实验报告.docx")

    print(f"\n输入文件: {default_md}")
    print(f"输出文件: {default_docx}")

    md_path = default_md
    docx_path = default_docx

    if not os.path.exists(md_path):
        print(f"错误: 文件 '{md_path}' 不存在！")
        return

    try:
        markdown_to_docx(md_path, docx_path)
    except Exception as e:
        print(f"转换过程中出错: {e}")

if __name__ == "__main__":
    main()