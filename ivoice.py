import json
from datetime import datetime
import os
from pathlib import Path

def create_invoice_pdf(invoice_number, invoice_date, due_date, customer_name, customer_address, customer_phone, customer_email, items_description, quantities, rates, tax_percentage=18):
    """
    Create a professional invoice PDF file for Apexnuera Technologies Pvt. Ltd.
    Uses ReportLab - automatically saves to Downloads folder.
    """
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image, PageBreak
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import inch, mm
        from reportlab.lib import colors
        from reportlab.lib.enums import TA_CENTER, TA_RIGHT, TA_LEFT, TA_JUSTIFY
        
        print("📄 Creating professional invoice PDF...")
        
        # Get Downloads folder path
        downloads_path = str(Path.home() / "Downloads")
        
        # Your logo path
        logo_path = "C:\\Users\\hp\\Downloads\\Outlook-5jkrjglx.png"
        
        # Convert comma separated strings to lists
        items = [item.strip() for item in items_description.split(',')]
        qty_list = [float(q.strip()) for q in quantities.split(',')]
        rate_list = [float(r.strip()) for r in rates.split(',')]
        
        # Calculate amounts
        subtotal = 0
        table_data = [['S.No', 'Description of Services', 'Qty', 'Rate (INR)', 'Amount (INR)']]
        
        for i, (item, qty, rate) in enumerate(zip(items, qty_list, rate_list), 1):
            amount = qty * rate
            subtotal += amount
            table_data.append([
                str(i),
                item,
                f"{qty:.0f}" if qty == int(qty) else f"{qty:.1f}",
                f"{rate:,.2f}",
                f"{amount:,.2f}"
            ])
        
        # Calculate tax and total
        tax_amount = subtotal * (tax_percentage / 100)
        total_amount = subtotal + tax_amount
        
        # Create PDF filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        pdf_filename = f"Invoice_{invoice_number}_{customer_name.replace(' ', '_')}_{timestamp}.pdf"
        pdf_path = os.path.join(downloads_path, pdf_filename)
        
        # Create PDF document with proper margins
        doc = SimpleDocTemplate(
            pdf_path, 
            pagesize=A4, 
            topMargin=20*mm,
            bottomMargin=20*mm,
            leftMargin=15*mm,
            rightMargin=15*mm
        )
        
        styles = getSampleStyleSheet()
        story = []
        
        # Professional color scheme
        primary_color = colors.HexColor('#2C3E50')  # Dark blue-grey
        accent_color = colors.HexColor('#E74C3C')   # Professional red
        light_grey = colors.HexColor('#F8F9FA')
        dark_grey = colors.HexColor('#6C757D')
        
        # Custom professional styles
        company_name_style = ParagraphStyle(
            'CompanyName',
            parent=styles['Normal'],
            fontSize=16,
            alignment=TA_CENTER,
            spaceAfter=5*mm,
            textColor=primary_color,
            fontName='Helvetica-Bold',
            letterSpacing=1
        )
        
        invoice_title_style = ParagraphStyle(
            'InvoiceTitle',
            parent=styles['Title'],
            fontSize=28,
            alignment=TA_CENTER,
            spaceAfter=8*mm,
            spaceBefore=3*mm,
            textColor=accent_color,
            fontName='Helvetica-Bold',
            letterSpacing=2
        )
        
        section_header_style = ParagraphStyle(
            'SectionHeader',
            parent=styles['Heading2'],
            fontSize=12,
            spaceAfter=3*mm,
            textColor=accent_color,
            fontName='Helvetica-Bold',
            borderWidth=0,
            borderColor=accent_color,
            borderPadding=2*mm
        )
        
        normal_text_style = ParagraphStyle(
            'NormalText',
            parent=styles['Normal'],
            fontSize=10,
            textColor=primary_color,
            fontName='Helvetica',
            leading=12
        )
        
        # Header section with logo
        header_table_data = []
        
        # Try to add logo with better sizing
        logo_cell = ""
        try:
            if os.path.exists(logo_path):
                logo = Image(logo_path, width=60*mm, height=30*mm, kind='proportional')
                logo.hAlign = 'LEFT'
                logo_cell = logo
        except:
            logo_cell = Paragraph("APEXNUERA<br/>TECHNOLOGIES", 
                                ParagraphStyle('LogoText', parent=company_name_style, 
                                             fontSize=14, textColor=accent_color))
        
        # Company info
        company_info = Paragraph("""
        <b>APEXNUERA TECHNOLOGIES PVT. LTD.</b><br/>
        Professional Software Solutions<br/>
        <font size="8" color="#6C757D">Email: info@apexnuera.com | Phone: +91-XXXXXXXXXX</font>
        """, ParagraphStyle('CompanyInfo', parent=normal_text_style, alignment=TA_RIGHT, fontSize=9))
        
        header_table = Table([[logo_cell, company_info]], colWidths=[70*mm, 110*mm])
        header_table.setStyle(TableStyle([
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('LEFTPADDING', (0, 0), (0, -1), 0),
            ('RIGHTPADDING', (1, 0), (1, -1), 0),
            ('TOPPADDING', (0, 0), (-1, -1), 2*mm),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 2*mm),
        ]))
        story.append(header_table)
        story.append(Spacer(1, 8*mm))
        
        # Invoice title
        story.append(Paragraph("INVOICE", invoice_title_style))
        
        # Horizontal line
        line_table = Table([['']], colWidths=[180*mm])
        line_table.setStyle(TableStyle([
            ('LINEBELOW', (0, 0), (-1, -1), 2, accent_color),
            ('TOPPADDING', (0, 0), (-1, -1), 0),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 5*mm),
        ]))
        story.append(line_table)
        story.append(Spacer(1, 3*mm))
        
        # Invoice details section
        invoice_details_data = [
            ['Invoice Number:', invoice_number, '', 'Invoice Date:', invoice_date],
            ['Due Date:', due_date, '', 'Generated on:', datetime.now().strftime('%d %B %Y')]
        ]
        
        invoice_details_table = Table(invoice_details_data, colWidths=[35*mm, 45*mm, 10*mm, 35*mm, 45*mm])
        invoice_details_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), light_grey),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTNAME', (3, 0), (3, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('PADDING', (0, 0), (-1, -1), 3*mm),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, -1), primary_color),
        ]))
        story.append(invoice_details_table)
        story.append(Spacer(1, 8*mm))
        
        # Bill To section
        story.append(Paragraph("BILL TO:", section_header_style))
        
        # Customer details in a clean box
        customer_details_data = [
            ['Client Name:', customer_name],
            ['Address:', customer_address],
            ['Phone:', customer_phone],
            ['Email:', customer_email]
        ]
        
        customer_table = Table(customer_details_data, colWidths=[35*mm, 135*mm])
        customer_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.white),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('PADDING', (0, 0), (-1, -1), 3*mm),
            ('LINEBELOW', (0, 0), (-1, 0), 1, accent_color),
            ('LINEBELOW', (0, -1), (-1, -1), 1, colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, -1), primary_color),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))
        story.append(customer_table)
        story.append(Spacer(1, 10*mm))
        
        # Services table with professional styling
        services_table = Table(table_data, colWidths=[15*mm, 85*mm, 20*mm, 30*mm, 30*mm])
        services_table.setStyle(TableStyle([
            # Header row
            ('BACKGROUND', (0, 0), (-1, 0), primary_color),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 11),
            ('PADDING', (0, 0), (-1, 0), 4*mm),
            
            # Data rows
            ('BACKGROUND', (0, 1), (-1, -1), colors.white),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -1), 10),
            ('PADDING', (0, 1), (-1, -1), 3*mm),
            
            # Alignment
            ('ALIGN', (0, 0), (0, -1), 'CENTER'),     # S.No
            ('ALIGN', (1, 0), (1, -1), 'LEFT'),       # Description
            ('ALIGN', (2, 0), (2, -1), 'CENTER'),     # Quantity
            ('ALIGN', (3, 0), (-1, -1), 'RIGHT'),     # Rate and Amount
            
            # Borders
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('LINEBELOW', (0, 0), (-1, 0), 2, primary_color),
            
            # Alternating row colors
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, light_grey]),
            
            # Text color
            ('TEXTCOLOR', (0, 1), (-1, -1), primary_color),
        ]))
        story.append(services_table)
        story.append(Spacer(1, 8*mm))
        
        # Financial summary - right aligned
        summary_spacer = Table([['', '']], colWidths=[100*mm, 80*mm])
        summary_spacer.setStyle(TableStyle([
            ('LEFTPADDING', (0, 0), (-1, -1), 0),
            ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ]))
        
        # Subtotal and Tax
        summary_normal_data = [
            ['Subtotal:', f'{subtotal:,.2f}'],
            [f'Tax ({tax_percentage}%):', f'{tax_amount:,.2f}']
        ]
        
        summary_normal_table = Table(summary_normal_data, colWidths=[40*mm, 40*mm])
        summary_normal_table.setStyle(TableStyle([
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 11),
            ('ALIGN', (0, 0), (0, -1), 'RIGHT'),
            ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
            ('PADDING', (0, 0), (-1, -1), 2*mm),
            ('TEXTCOLOR', (0, 0), (-1, -1), primary_color),
            ('LINEBELOW', (0, -1), (-1, -1), 1, colors.grey),
        ]))
        
        # Position summary on right
        positioned_summary = Table([['', summary_normal_table]], colWidths=[100*mm, 80*mm])
        positioned_summary.setStyle(TableStyle([
            ('LEFTPADDING', (0, 0), (-1, -1), 0),
            ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ]))
        story.append(positioned_summary)
        
        # Total amount - highlighted
        total_data = [['TOTAL AMOUNT:', f'INR {total_amount:,.2f}']]
        total_table = Table(total_data, colWidths=[40*mm, 40*mm])
        total_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), accent_color),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.white),
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 12),
            ('ALIGN', (0, 0), (-1, -1), 'RIGHT'),
            ('PADDING', (0, 0), (-1, -1), 3*mm),
            ('LINEABOVE', (0, 0), (-1, -1), 2, accent_color),
        ]))
        
        # Position total on right
        positioned_total = Table([['', total_table]], colWidths=[100*mm, 80*mm])
        positioned_total.setStyle(TableStyle([
            ('LEFTPADDING', (0, 0), (-1, -1), 0),
            ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ]))
        story.append(positioned_total)
        story.append(Spacer(1, 12*mm))
        
        # Payment terms in a professional box
        terms_style = ParagraphStyle(
            'Terms',
            parent=normal_text_style,
            fontSize=9,
            leading=11,
            leftIndent=3*mm,
            spaceBefore=2*mm,
            spaceAfter=2*mm
        )
        
        terms_content = Paragraph(f"""
        <b>PAYMENT TERMS & CONDITIONS:</b><br/><br/>
        • Payment is due by {due_date} as specified above<br/>
        • Late payments will incur a 2% monthly service charge<br/>
        • All amounts are quoted in Indian Rupees (INR)<br/>
        • This invoice is system generated and legally valid without signature<br/>
        • For queries, contact: accounts@apexnuera.com
        """, terms_style)
        
        terms_table = Table([[terms_content]], colWidths=[180*mm])
        terms_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), light_grey),
            ('PADDING', (0, 0), (-1, -1), 4*mm),
            ('LINEABOVE', (0, 0), (-1, -1), 1, colors.grey),
            ('LINEBELOW', (0, 0), (-1, -1), 1, colors.grey),
        ]))
        story.append(terms_table)
        story.append(Spacer(1, 10*mm))
        
        # Professional footer
        footer_style = ParagraphStyle(
            'Footer',
            parent=normal_text_style,
            fontSize=11,
            alignment=TA_CENTER,
            textColor=accent_color,
            fontName='Helvetica-Bold'
        )
        
        footer_info_style = ParagraphStyle(
            'FooterInfo',
            parent=normal_text_style,
            fontSize=8,
            alignment=TA_CENTER,
            textColor=dark_grey,
            spaceBefore=3*mm
        )
        
        story.append(Paragraph("Thank you for choosing Apexnuera Technologies!", footer_style))
        story.append(Paragraph("We appreciate your business and look forward to serving you again.", footer_style))
        story.append(Paragraph(f"Invoice generated on {datetime.now().strftime('%d %B %Y at %I:%M %p')}", footer_info_style))
        
        # Build PDF
        doc.build(story)
        
        print(f"✅ Professional invoice PDF created successfully!")
        print(f"📁 Saved to: {pdf_path}")
        print(f"📄 Filename: {pdf_filename}")
        
        # Try to open Downloads folder
        try:
            os.startfile(str(Path.home() / "Downloads"))
            print("📁 Downloads folder opened!")
        except:
            print("💡 Check your Downloads folder for the PDF")
        
        return pdf_path
        
    except ImportError:
        print("❌ ReportLab not installed!")
        print("📦 Install using: pip install reportlab")
        return None
    except Exception as e:
        print(f"❌ Error creating PDF: {str(e)}")
        return None

# Main execution
if __name__ == "__main__":
    print("🏢 Apexnuera Technologies - Professional Invoice Generator")
    print("📄 Creates beautiful, professional PDF invoices")
    print("=" * 65)
    
    print("\n📋 Enter invoice details:")
    print("Format: invoice_number, invoice_date, due_date, customer_name, customer_address, customer_phone, customer_email, items_description, quantities, rates, tax_percentage")
    print("\n💡 Example: INV-2024-001, 27/09/2024, 27/10/2024, ABC Corporation, 123 Business District New Delhi 110001, +91-9876543210, contact@abccorp.com, Web Application Development;Mobile App Development;Database Setup, 1;1;1, 75000;50000;25000, 18")
    print("\nNote: Use semicolon (;) to separate multiple items/quantities/rates")
    print("=" * 65)
    
    user_input = input("\nEnter details (or press Enter for demo): ").strip()
    
    # Use professional demo data if no input
    if not user_input:
        user_input = "INV-2024-001, 27/09/2024, 27/10/2024, Tech Solutions Pvt Ltd, 456 Corporate Plaza Sector 62 Noida UP 201301, +91-9876543210, billing@techsolutions.com, Custom Web Application Development;Mobile App Development with Backend;Database Design and Implementation, 1;1;1, 85000;65000;35000, 18"
        print(f"📝 Using professional demo data")
    
    try:
        # Parse input
        parts = [part.strip() for part in user_input.split(',')]
        
        if len(parts) < 10:
            raise ValueError("Please provide at least 10 comma-separated values")
        
        invoice_number = parts[0]
        invoice_date = parts[1]
        due_date = parts[2]
        customer_name = parts[3]
        customer_address = parts[4]
        customer_phone = parts[5]
        customer_email = parts[6]
        
        # Convert semicolons to commas for multiple items
        items_description = parts[7].replace(';', ',')
        quantities = parts[8].replace(';', ',')
        rates = parts[9].replace(';', ',')
        
        # Optional tax percentage
        tax_percentage = float(parts[10]) if len(parts) > 10 and parts[10] else 18.0
        
        # Generate PDF
        pdf_path = create_invoice_pdf(
            invoice_number=invoice_number,
            invoice_date=invoice_date,
            due_date=due_date,
            customer_name=customer_name,
            customer_address=customer_address,
            customer_phone=customer_phone,
            customer_email=customer_email,
            items_description=items_description,
            quantities=quantities,
            rates=rates,
            tax_percentage=tax_percentage
        )
        
        if pdf_path:
            print(f"\n🎉 SUCCESS! Professional PDF invoice created!")
            print(f"📂 File: {os.path.basename(pdf_path)}")
            print(f"📍 Location: Downloads folder")
            print(f"💼 Ready for business use!")
        else:
            print("\n❌ Failed to create PDF. Make sure ReportLab is installed:")
            print("   pip install reportlab")
            
    except ValueError as ve:
        print(f"\n❌ Input Error: {str(ve)}")
        print("Please check the format and try again.")
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        print("Please check your input and try again.")