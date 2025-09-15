from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
import io

def generate_job_pdf(job):
    """
    Generate a PDF for job details
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []
    
    # Title
    title = Paragraph(f"<b>{job.title}</b>", styles['Title'])
    story.append(title)
    story.append(Spacer(1, 12))
    
    # Company
    company = Paragraph(f"<b>Company:</b> {job.company}", styles['Normal'])
    story.append(company)
    story.append(Spacer(1, 6))
    
    # Location
    if job.location:
        location = Paragraph(f"<b>Location:</b> {job.location}", styles['Normal'])
        story.append(location)
        story.append(Spacer(1, 6))
    
    # Salary
    if job.salary:
        salary = Paragraph(f"<b>Salary:</b> {job.salary}", styles['Normal'])
        story.append(salary)
        story.append(Spacer(1, 6))
    
    # Job Type
    if job.job_type:
        job_type = Paragraph(f"<b>Job Type:</b> {job.job_type}", styles['Normal'])
        story.append(job_type)
        story.append(Spacer(1, 6))
    
    # Posted Date
    posted_date = Paragraph(f"<b>Posted:</b> {job.posted_date.strftime('%B %d, %Y')}", styles['Normal'])
    story.append(posted_date)
    story.append(Spacer(1, 12))
    
    # Description
    description = Paragraph(f"<b>Description:</b><br/>{job.description}", styles['Normal'])
    story.append(description)
    story.append(Spacer(1, 12))
    
    # Requirements
    if job.requirements:
        requirements = Paragraph(f"<b>Requirements:</b><br/>{job.requirements}", styles['Normal'])
        story.append(requirements)
    
    doc.build(story)
    buffer.seek(0)
    return buffer