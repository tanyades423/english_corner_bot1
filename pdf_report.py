# pdf_report.py
import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime
import matplotlib.pyplot as plt
from io import BytesIO

def make_pdf_report(user_name, record):
    os.makedirs("tmp", exist_ok=True)
    filename = f"tmp/report_{user_name}_{int(datetime.utcnow().timestamp())}.pdf"
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 80, "Tatty’s English Corner — Individual Report")

    c.setFont("Helvetica", 12)
    c.drawString(50, height - 120, f"User: {user_name}")
    c.drawString(50, height - 140, f"Date (UTC): {record.get('date')}")
    c.drawString(50, height - 160, f"Test: {record.get('test_type')}")
    c.drawString(50, height - 180, f"Score: {record.get('score')} / {record.get('total')}")
    c.drawString(50, height - 200, f"Level: {record.get('level')}")
    c.drawString(50, height - 220, "Advice:")
    text = c.beginText(50, height - 240)
    text.textLines(record.get("advice", ""))
    c.drawText(text)

    # диаграмма (простая)
    try:
        fig = plt.figure(figsize=(4,2))
        plt.bar(["score","left"], [record.get("score"), max(record.get("total")-record.get("score"),0)])
        plt.title("Score overview")
        buf = BytesIO()
        plt.savefig(buf, format="PNG", bbox_inches='tight')
        plt.close(fig)
        buf.seek(0)
        c.drawImage(buf, 50, height - 420, width=400, height=120)
    except Exception:
        pass

    c.showPage()
    c.save()
    return filename
