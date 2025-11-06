from io import BytesIO
from django.http import HttpResponse
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)
from django.utils import timezone
from ..models import Investor, Investment, Distribution


def generate_investor_report(investor_id):
    """Generate PDF summary for a specific investor."""
    investor = Investor.objects.get(id=investor_id)
    investments = investor.investments.select_related("project")
    distributions = Distribution.objects.filter(investment__investor=investor)

    total_invested = sum(inv.amount for inv in investments)
    total_distributed = sum(d.amount for d in distributions)
    outstanding = total_invested - total_distributed

    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, title=f"Investor Report - {investor.entity_name}")
    styles = getSampleStyleSheet()
    elements = []

    # Header
    elements.append(Paragraph(f"<b>Investor Report</b>", styles["Title"]))
    elements.append(Paragraph(f"Entity: {investor.entity_name or investor.user.username}", styles["Normal"]))
    elements.append(Paragraph(f"Email: {investor.contact_email}", styles["Normal"]))
    elements.append(Paragraph(f"Date: {timezone.now().strftime('%Y-%m-%d')}", styles["Normal"]))
    elements.append(Spacer(1, 0.3 * inch))

    # Summary table
    summary_data = [
        ["Metric", "Amount (USD)"],
        ["Total Invested", f"${total_invested:,.2f}"],
        ["Total Distributed", f"${total_distributed:,.2f}"],
        ["Outstanding Balance", f"${outstanding:,.2f}"],
    ]
    summary_table = Table(summary_data, colWidths=[3 * inch, 3 * inch])
    summary_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ]))
    elements.append(summary_table)
    elements.append(Spacer(1, 0.4 * inch))

    # Investments
    if investments:
        elements.append(Paragraph("<b>Investments</b>", styles["Heading2"]))
        invest_data = [["Project", "Amount", "Committed On", "Disbursed On"]]
        for inv in investments:
            invest_data.append([
                inv.project.name, f"${inv.amount:,.2f}",
                inv.committed_on.strftime("%Y-%m-%d"),
                inv.disbursed_on.strftime("%Y-%m-%d") if inv.disbursed_on else "—",
            ])
        invest_table = Table(invest_data, colWidths=[2.5*inch, 1.2*inch, 1.3*inch, 1.3*inch])
        invest_table.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ]))
        elements.append(invest_table)
        elements.append(Spacer(1, 0.4 * inch))

    # Distributions
    if distributions:
        elements.append(Paragraph("<b>Distributions</b>", styles["Heading2"]))
        dist_data = [["Project", "Amount", "Date", "Note"]]
        for d in distributions:
            dist_data.append([
                d.investment.project.name, f"${d.amount:,.2f}",
                d.distributed_on.strftime("%Y-%m-%d"), d.note or "",
            ])
        dist_table = Table(dist_data, colWidths=[2.5*inch, 1.2*inch, 1.2*inch, 1.5*inch])
        dist_table.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ]))
        elements.append(dist_table)

    doc.build(elements)
    buffer.seek(0)
    return buffer
