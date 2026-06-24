import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

def generate_pdf(output_path):
    # Setup document with 0.5 inch margins to maximize usable area for a clean 1-page layout
    doc = SimpleDocTemplate(
        output_path, 
        pagesize=letter, 
        rightMargin=36, 
        leftMargin=36, 
        topMargin=36, 
        bottomMargin=36
    )
    story = []
    
    styles = getSampleStyleSheet()
    
    # Custom color palette (Modern Slate/Blue)
    PRIMARY_COLOR = colors.HexColor('#0F172A')   # Dark Slate
    ACCENT_COLOR = colors.HexColor('#2563EB')    # Blue Accent
    TEXT_COLOR = colors.HexColor('#334155')      # Charcoal Text
    LIGHT_BG = colors.HexColor('#F8FAFC')        # Soft gray/blue background
    BORDER_COLOR = colors.HexColor('#E2E8F0')    # Light Border
    
    # Custom Typography Styles
    title_style = ParagraphStyle(
        'HeaderTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=PRIMARY_COLOR,
        spaceAfter=2
    )
    
    subtitle_style = ParagraphStyle(
        'HeaderSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=14,
        textColor=ACCENT_COLOR,
        spaceAfter=4
    )
    
    contact_style = ParagraphStyle(
        'HeaderContact',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=12,
        textColor=TEXT_COLOR,
        spaceAfter=10
    )
    
    section_heading = ParagraphStyle(
        'SectionHeading',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=14,
        textColor=PRIMARY_COLOR,
        spaceAfter=2
    )
    
    project_title_style = ParagraphStyle(
        'ProjTitle',
        parent=styles['Heading3'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=12,
        textColor=ACCENT_COLOR,
    )
    
    tech_badge_style = ParagraphStyle(
        'TechBadge',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=8.5,
        leading=10,
        textColor=colors.HexColor('#475569'),
    )
    
    body_style = ParagraphStyle(
        'ProjBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=12,
        textColor=TEXT_COLOR,
    )
    
    # --- HEADER SECTION ---
    header_content = []
    header_content.append(Paragraph("HUGH SUMMERHAYS", title_style))
    header_content.append(Paragraph("SENIOR SYSTEMS ENGINEER & SOLUTIONS ARCHITECT  |  38 YEARS OF EXPERIENCE", subtitle_style))
    header_content.append(Paragraph("Email: hsummerhays@gmail.com  |  Phone: (801) 404-0348  |  Salt Lake City, UT", contact_style))
    
    # We put header in a nice clean borderless table
    header_table = Table([[header_content]], colWidths=[540])
    header_table.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LINEBELOW', (0,0), (-1,-1), 1.5, PRIMARY_COLOR),
    ]))
    story.append(header_table)
    story.append(Spacer(1, 10))
    
    # --- PROJECTS SUMMARY ---
    story.append(Paragraph("<b>KEY PROJECT HIGHLIGHTS & ARCHITECTURAL CASE STUDIES</b>", section_heading))
    story.append(Spacer(1, 6))
    
    projects_data = [
        {
            "title": "Kafka Distributed Systems Project",
            "tech": "Technologies: Java 25, Spring Boot 4, Apache Kafka (KRaft), Redis, Zipkin/Brave Distributed Tracing, Docker",
            "desc": "Built a high-throughput event-driven microservices architecture showcasing virtual thread concurrency and reactive patterns. Engineered 20 virtual threads simulating high-volume asynchronous message ingestion pipelines on a local KRaft broker, integrating distributed tracing spans for end-to-end performance observability, error tracking, and cluster health monitoring."
        },
        {
            "title": "Spring Boot & Java Enterprise Modernization",
            "tech": "Technologies: Java 17+, Spring Boot 3.x, Spring Security (OAuth2), JPA/Hibernate, Gradle, RESTful Web APIs",
            "desc": "Led multi-phase migrations of legacy enterprise backends to modern Spring Boot stack. Upgraded dependencies, resolved security vulnerabilities, and restructured monolithic architectures to support containerized cloud-ready environments. Refactored REST controllers and database integration layers, drastically improving response times and maintainability."
        },
        {
            "title": "DailyNotes Productivity Ecosystem",
            "tech": "Technologies: C#, .NET Core, Blazor WebAssembly, Angular, SQL Server, MySQL, CSV Sync Engine",
            "desc": "Designed, developed, and maintained a proprietary personal task management, time-tracking, and productivity dashboard utilized daily for 18+ years. Standardized schema logs containing thousands of records of billing reconciliation, work tasks, and time stats, providing sub-second analytical reporting and full-text search capability."
        },
        {
            "title": "SellMedia Modernization & Data Integration",
            "tech": "Technologies: MySQL, FileMaker, PHP, C# Scripts, Liferay CMS, MediaSphere Integration",
            "desc": "Successfully re-engineered and modernized a legacy corporate billing, permissions, CRM, and royalty reporting system. Replaced archaic database architectures with a robust MySQL relational model, integrated CRM lists with enterprise Outlook folders via custom C# scripts, and engineered bridges to tie FileMaker schemas to Liferay and MediaSphere portals."
        },
        {
            "title": "Terraform & AWS Cloud Infrastructure",
            "tech": "Technologies: Terraform, AWS App Runner, S3, CloudFront Website Hosting, ECS/EKS planning",
            "desc": "Designed and deployed containerized application architectures using Infrastructure as Code (IaC). Provisions AWS App Runner for API deployment, and hosts single-page frontends via secure S3 and CloudFront distributions, enforcing automated deployments and eliminating configuration drift."
        }
    ]
    
    for proj in projects_data:
        proj_content = []
        proj_content.append(Paragraph(proj["title"], project_title_style))
        proj_content.append(Spacer(1, 2))
        proj_content.append(Paragraph(proj["tech"], tech_badge_style))
        proj_content.append(Spacer(1, 3))
        proj_content.append(Paragraph(proj["desc"], body_style))
        
        proj_table = Table([[proj_content]], colWidths=[530])
        proj_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), LIGHT_BG),
            ('BOX', (0,0), (-1,-1), 0.5, BORDER_COLOR),
            ('TOPPADDING', (0,0), (-1,-1), 8),
            ('BOTTOMPADDING', (0,0), (-1,-1), 8),
            ('LEFTPADDING', (0,0), (-1,-1), 10),
            ('RIGHTPADDING', (0,0), (-1,-1), 10),
        ]))
        story.append(proj_table)
        story.append(Spacer(1, 8))
        
    doc.build(story)
    print("PDF generated successfully.")

if __name__ == '__main__':
    output_pdf = "Hugh_Summerhays_Highlights.pdf"
    generate_pdf(output_pdf)
