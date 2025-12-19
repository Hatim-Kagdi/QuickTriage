from fpdf import FPDF
from src import gemini_reporter

def sanitize(text):
    return text.encode("latin-1", "replace").decode("latin-1")

def export_to_pdf(results, filename="reports/report.pdf"):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    try:
        ai_report = gemini_reporter.generate_ai_report(results)
        pdf.set_font("Arial", style="B", size=14)
        pdf.cell(200, 10, txt=sanitize("AI-Generated Incident Report"), ln=True)
        pdf.set_font("Arial", size=12)
        for line in ai_report.splitlines():
            pdf.multi_cell(0, 10, sanitize(line))
    except Exception as e:
        pdf.set_font("Arial", style="B", size=14)
        pdf.cell(200, 10, txt=sanitize("AI Report Error"), ln=True)
        pdf.set_font("Arial", size=12)
        pdf.multi_cell(0, 10, sanitize(str(e)))

    pdf.output(filename)