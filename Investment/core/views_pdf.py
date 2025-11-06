from django.http import FileResponse, Http404
from .utils.pdf_reports import generate_investor_report
from .models import Investor

def investor_report_pdf(request, investor_id):
    try:
        investor = Investor.objects.get(pk=investor_id)
    except Investor.DoesNotExist:
        raise Http404("Investor not found")

    pdf_buffer = generate_investor_report(investor_id)
    filename = f"Investor_Report_{investor.entity_name or investor.user.username}.pdf"
    return FileResponse(pdf_buffer, as_attachment=True, filename=filename)
