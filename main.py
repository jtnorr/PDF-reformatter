import os
import argparse
import sys
from pypdf import PdfReader, PdfWriter

def read_pdf(pdf_path) -> PdfReader:
    """Reads a PDF file and returns a PdfReader object for further processing."""
    reader = PdfReader(pdf_path)
    return reader

def remove_blank_pages(in_pdf_file):
    if not isinstance(in_pdf_file, PdfReader):
        in_pdf_file = read_pdf(in_pdf_file)

    output_file = PdfWriter()
    for page in in_pdf_file.pages:
        text = page.extract_text() or ""
        if text.strip() != "":
            output_file.add_page(page)
            
            
    return output_file

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Remove blank pages from a PDF file.")
    parser.add_argument("pdf_file", help="PDF file to process.")
    args = parser.parse_args()
    
    current = os.getcwd()
    pdf_path = os.path.abspath(os.path.join(current, args.pdf_file))
    pdf_folder = os.path.dirname(pdf_path)
    
    if not os.path.isfile(pdf_path):
        print(f"Error: File '{pdf_path}' does not exist.")
        sys.exit(1)

    file = read_pdf(pdf_path)
    blanks_removed_pdf = remove_blank_pages(pdf_path)
    pdf_name = os.path.splitext(os.path.basename(pdf_path))[0]
    output_path = os.path.join(pdf_folder, f"{pdf_name}_no_blank_pages.pdf")
    
    with open(output_path, "wb") as output_file:
        blanks_removed_pdf.write(output_file)
    print(f"Blank pages removed. Processed file saved as '{output_path}'.")
    print(f"Pages removed: {len(file.pages) - len(blanks_removed_pdf.pages)}")