import os
import re
import html
import shutil
import subprocess

MD_PATH = r'C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\CivicLens_Knowledge_Graph.md'
HTML_PATH = r'C:\Users\shrey\CivicLens\scratch\CivicLens_Knowledge_Graph.html'
PDF_OUT = r'C:\Users\shrey\Downloads\CivicLens_Knowledge_Graph.pdf'

with open(MD_PATH, 'r', encoding='utf-8') as f:
    md = f.read()

# Simple clean Markdown + Mermaid -> HTML converter
lines = md.splitlines()
html_parts = []
i = 0
in_table = False
in_list = False

def inline_fmt(txt):
    t = html.escape(txt)
    # Protect inline code spans first so asterisks inside `charts/*` don't break bold matching
    code_spans = []
    def _save_code(m):
        code_spans.append(f'<code>{m.group(1)}</code>')
        return f'@@CODE{len(code_spans)-1}@@'
    t = re.sub(r'`([^`]+)`', _save_code, t)
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', t)
    t = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', t)
    for idx_c, span in enumerate(code_spans):
        t = t.replace(f'@@CODE{idx_c}@@', span)
    return t

while i < len(lines):
    line = lines[i]
    stripped = line.strip()

    # Mermaid block
    if stripped == '```mermaid':
        if in_list:
            html_parts.append('</ol>' if in_list == 'ol' else '</ul>')
            in_list = False
        if in_table:
            html_parts.append('</tbody></table>')
            in_table = False
        m_lines = []
        i += 1
        while i < len(lines) and lines[i].strip() != '```':
            m_lines.append(lines[i])
            i += 1
        mermaid_src = '\n'.join(m_lines)
        html_parts.append(f'<div class="diagram-card"><pre class="mermaid">{html.escape(mermaid_src)}</pre></div>')
        i += 1
        continue

    # Horizontal rule
    if stripped == '---':
        if in_list:
            html_parts.append('</ol>' if in_list == 'ol' else '</ul>')
            in_list = False
        if in_table:
            html_parts.append('</tbody></table>')
            in_table = False
        html_parts.append('<hr/>')
        i += 1
        continue

    # Headings
    if stripped.startswith('# '):
        html_parts.append(f'<h1>{inline_fmt(stripped[2:])}</h1>')
        i += 1
        continue
    if stripped.startswith('## '):
        if in_list:
            html_parts.append('</ol>' if in_list == 'ol' else '</ul>')
            in_list = False
        html_parts.append(f'<h2>{inline_fmt(stripped[3:])}</h2>')
        i += 1
        continue
    if stripped.startswith('### '):
        if in_list:
            html_parts.append('</ol>' if in_list == 'ol' else '</ul>')
            in_list = False
        html_parts.append(f'<h3>{inline_fmt(stripped[4:])}</h3>')
        i += 1
        continue

    # Blockquote
    if stripped.startswith('> '):
        html_parts.append(f'<blockquote>{inline_fmt(stripped[2:])}</blockquote>')
        i += 1
        continue

    # Table
    if stripped.startswith('|') and stripped.endswith('|'):
        cells = [c.strip() for c in stripped.strip('|').split('|')]
        if all(set(c) <= set('-: ') for c in cells):
            i += 1
            continue
        if not in_table:
            html_parts.append('<table><thead><tr>' + ''.join(f'<th>{inline_fmt(c)}</th>' for c in cells) + '</tr></thead><tbody>')
            in_table = True
        else:
            html_parts.append('<tr>' + ''.join(f'<td>{inline_fmt(c)}</td>' for c in cells) + '</tr>')
        i += 1
        continue
    elif in_table:
        html_parts.append('</tbody></table>')
        in_table = False

    # Ordered list
    m_ol = re.match(r'^(\d+)\.\s+(.*)$', stripped)
    if m_ol:
        if in_list != 'ol':
            if in_list:
                html_parts.append('</ul>')
            html_parts.append('<ol>')
            in_list = 'ol'
        html_parts.append(f'<li>{inline_fmt(m_ol.group(2))}</li>')
        i += 1
        continue

    # Unordered list (skip if indented sub-bullet inside ordered list)
    if line.startswith('   - ') and in_list == 'ol':
        html_parts.append(f'<div class="sub-note">&bull; {inline_fmt(stripped[2:])}</div>')
        i += 1
        continue

    if stripped.startswith('- '):
        if in_list != 'ul':
            if in_list:
                html_parts.append('</ol>')
            html_parts.append('<ul>')
            in_list = 'ul'
        html_parts.append(f'<li>{inline_fmt(stripped[2:])}</li>')
        i += 1
        continue

    if stripped == '':
        if in_list:
            html_parts.append('</ol>' if in_list == 'ol' else '</ul>')
            in_list = False
        i += 1
        continue

    html_parts.append(f'<p>{inline_fmt(stripped)}</p>')
    i += 1

if in_list:
    html_parts.append('</ol>' if in_list == 'ol' else '</ul>')
if in_table:
    html_parts.append('</tbody></table>')

full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<title>CivicLens — Codebase Knowledge Graph & Architectural Tour</title>
<style>
  @page {{ size: A4; margin: 14mm 14mm 16mm 14mm; }}
  body {{
    font-family: 'Segoe UI', Arial, sans-serif;
    color: #0f172a;
    line-height: 1.5;
    font-size: 10.5pt;
    margin: 0;
    padding: 0;
  }}
  h1 {{
    font-size: 20pt;
    color: #0f172a;
    border-bottom: 3px solid #0f766e;
    padding-bottom: 6px;
    margin-top: 0;
  }}
  h2 {{
    font-size: 14pt;
    color: #0f766e;
    margin-top: 20px;
    margin-bottom: 8px;
    page-break-after: avoid;
  }}
  h3 {{
    font-size: 11.5pt;
    color: #1e293b;
    margin-top: 14px;
    page-break-after: avoid;
  }}
  blockquote {{
    background: #f0fdfa;
    border-left: 4px solid #0f766e;
    padding: 8px 12px;
    margin: 10px 0 14px 0;
    color: #134e4a;
    font-size: 9.8pt;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 10px 0 14px 0;
    font-size: 9.5pt;
    break-inside: avoid;
  }}
  th, td {{
    border: 1px solid #cbd5e1;
    padding: 6px 8px;
    text-align: left;
  }}
  th {{
    background: #f1f5f9;
    font-weight: 700;
    color: #0f172a;
  }}
  code {{
    background: #f1f5f9;
    padding: 1px 4px;
    border-radius: 3px;
    font-family: Consolas, monospace;
    font-size: 9pt;
    color: #0f172a;
  }}
  a {{ color: #0f766e; text-decoration: none; }}
  hr {{ border: none; border-top: 1px solid #e2e8f0; margin: 14px 0; }}
  .diagram-card {{
    border: 1px solid #cbd5e1;
    border-radius: 8px;
    background: #ffffff;
    padding: 10px;
    margin: 10px 0 16px 0;
    text-align: center;
    break-inside: avoid;
    page-break-inside: avoid;
  }}
  .diagram-card svg {{
    max-width: 100% !important;
    height: auto !important;
  }}
  .sub-note {{
    margin-left: 18px;
    color: #334155;
    font-size: 9.8pt;
  }}
  ol li, ul li {{ margin-bottom: 5px; }}
</style>
</head>
<body>
{''.join(html_parts)}
<script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
<script>
  mermaid.initialize({{ startOnLoad: true, theme: 'default', securityLevel: 'loose' }});
</script>
</body>
</html>"""

with open(HTML_PATH, 'w', encoding='utf-8') as f:
    f.write(full_html)

chrome = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
if not os.path.exists(chrome):
    chrome = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'

cmd = [
    chrome,
    '--headless=new',
    '--disable-gpu',
    '--virtual-time-budget=12000',
    '--no-pdf-header-footer',
    f'--print-to-pdf={PDF_OUT}',
    HTML_PATH
]
subprocess.run(cmd, check=True)

dsts = [
    r'C:\Users\shrey\CivicLens\CivicLens_Knowledge_Graph.pdf',
    r'C:\Users\shrey\CivicLens\public\CivicLens_Knowledge_Graph.pdf',
    r'C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\CivicLens_Knowledge_Graph.pdf'
]
for d in dsts:
    shutil.copy2(PDF_OUT, d)

print("Generated PDF:", PDF_OUT, os.path.getsize(PDF_OUT), "bytes")
