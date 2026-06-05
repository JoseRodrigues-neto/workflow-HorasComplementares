from fpdf import FPDF
import sys

def md_to_pdf(md_file, pdf_file):
    with open(md_file, 'r', encoding='utf-8') as f:
        linhas = f.readlines()
        
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    
    for linha in linhas:
        linha = linha.strip()
        if not linha:
            pdf.ln(5)
            continue
            
        if linha.startswith('# '):
            pdf.set_font("Helvetica", style="B", size=16)
            pdf.cell(0, 10, txt=linha[2:], ln=1)
            pdf.set_font("Helvetica", size=12)
        elif linha.startswith('## '):
            pdf.set_font("Helvetica", style="B", size=14)
            pdf.cell(0, 10, txt=linha[3:], ln=1)
            pdf.set_font("Helvetica", size=12)
        elif linha.startswith('### '):
            pdf.set_font("Helvetica", style="B", size=13)
            pdf.cell(0, 10, txt=linha[4:], ln=1)
            pdf.set_font("Helvetica", size=12)
        else:
            # Handle table lines roughly or bold markers
            linha = linha.replace('**', '')
            pdf.cell(0, 8, txt=linha, ln=1)
            
    pdf.output(pdf_file)

if __name__ == "__main__":
    if len(sys.argv) > 2:
        md_to_pdf(sys.argv[1], sys.argv[2])
