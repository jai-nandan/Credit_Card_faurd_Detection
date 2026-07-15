from reportlab.platypus import SimpleDocTemplate
from pathlib import Path

def generate_pdf_report(transaction,prediction,probability,risk,reasons,output_path):
    doc=SimpleDocTemplate(str(output_path))
    from reportlab.platypus import Paragraph
    from reportlab.lib.styles import getSampleStyleSheet
    styles=getSampleStyleSheet()
    story=[]
    result=prediction if isinstance(prediction,str) else ("Fraud" if prediction else "Genuine")
    story.append(Paragraph(f"<b>Prediction:</b> {result}",styles["Normal"]))
    story.append(Paragraph(f"<b>Probability:</b> {probability:.2f}%",styles["Normal"]))
    story.append(Paragraph(f"<b>Risk Score:</b> {risk}/100",styles["Normal"]))
    for r in reasons:
        story.append(Paragraph("• "+r,styles["Normal"]))
    doc.build(story)
    return output_path
