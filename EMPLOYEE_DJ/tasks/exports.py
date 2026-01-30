import pandas as pd
from django.http import HttpResponse
from tasks.models import Task
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from io import BytesIO

def export_tasks_csv(queryset):
    df = pd.DataFrame(list(queryset.values(
        'title', 'project__name', 'assigned_to__email', 'deadline', 'priority', 'status'
    )))
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="tasks_report.csv"'
    df.to_csv(path_or_buf=response, index=False)
    return response

def export_tasks_excel(queryset):
    df = pd.DataFrame(list(queryset.values(
        'title', 'project__name', 'assigned_to__email', 'deadline', 'priority', 'status'
    )))
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Tasks')
    
    response = HttpResponse(
        output.getvalue(),
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename="tasks_report.xlsx"'
    return response

def export_tasks_pdf(queryset):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="tasks_report.pdf"'
    
    buffer = BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)
    p.setFont("Helvetica-Bold", 16)
    p.drawString(100, 750, "Task Management Platform - Tasks Report")
    
    p.setFont("Helvetica", 10)
    y = 720
    for task in queryset:
        p.drawString(100, y, f"Title: {task.title} | Status: {task.status} | Priority: {task.priority}")
        y -= 20
        if y < 50:
            p.showPage()
            y = 750
            
    p.showPage()
    p.save()
    
    response.write(buffer.getvalue())
    buffer.close()
    return response
