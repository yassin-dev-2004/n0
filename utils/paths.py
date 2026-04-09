from datetime import datetime
import os

def get_paths():
    # Get the current date and time
    now = datetime.now()

    # Create a base path in the format: YYYY/MM/DD
    base = f"{now.year}/{now.month:02}/{now.day:02}"

    # Define directories for HTML and PDF reports
    html_dir = f"reports/html/{base}"
    pdf_dir = f"reports/pdf/{base}"

    # Create directories if they do not already exist
    os.makedirs(html_dir, exist_ok=True)
    os.makedirs(pdf_dir, exist_ok=True)

    # Generate a filename based on the current time (HH-MM-SS)
    filename = now.strftime("%H-%M-%S")

    # Return full paths for HTML and PDF files
    return (
        f"{html_dir}/{filename}.html",
        f"{pdf_dir}/{filename}.pdf"
    )