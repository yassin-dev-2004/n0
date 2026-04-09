from weasyprint import HTML, CSS

def generate_pdf(html_path, pdf_path):
    HTML(html_path).write_pdf(
        pdf_path,
        stylesheets=[
            CSS(string="""
                @page {
                    size: A4;
                    margin: 0;
                    background: #0b1120;
                }

                html, body {
                    background: #0b1120 !important;
                    color: #e2e8f0;
                }
            """)
        ]
    )

    print(f"✅ PDF généré : {pdf_path}")