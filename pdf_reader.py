"""
PDF Reader Script for Legal Documents
This script reads and extracts text from legal PDFs
"""

import PyPDF2
import os

def list_all_pdfs():
    """List all PDFs in data/Raw folder"""
    raw_folder = "data/Raw"
    
    if not os.path.exists(raw_folder):
        print(f"❌ Folder '{raw_folder}' not found!")
        return []
    
    pdfs = [f for f in os.listdir(raw_folder) if f.endswith('.pdf')]
    
    print(f"\n📚 Found {len(pdfs)} PDF file(s) in data/Raw:")
    print("-" * 50)
    for i, pdf in enumerate(pdfs, 1):
        file_path = os.path.join(raw_folder, pdf)
        file_size = os.path.getsize(file_path) / (1024 * 1024)  # Convert to MB
        print(f"  {i}. {pdf} ({file_size:.2f} MB)")
    print("-" * 50)
    
    return pdfs

def read_pdf_info(pdf_path):
    """Read basic information from PDF"""
    print(f"\n📖 Reading: {os.path.basename(pdf_path)}")
    print("=" * 50)
    
    try:
        with open(pdf_path, 'rb') as file:
            pdf = PyPDF2.PdfReader(file)
            
            # Get total pages
            total_pages = len(pdf.pages)
            print(f"✅ Total Pages: {total_pages}")
            
            # Get metadata
            metadata = pdf.metadata
            if metadata:
                print(f"📋 Title: {metadata.get('/Title', 'N/A')}")
                print(f"👤 Author: {metadata.get('/Author', 'N/A')}")
            
            # Extract first page text (preview)
            if total_pages > 0:
                first_page = pdf.pages[0].extract_text()
                print(f"\n--- First Page Preview (first 300 chars) ---")
                print(first_page[:300])
                print("...")
            
            print("=" * 50)
            
    except Exception as e:
        print(f"❌ Error reading PDF: {e}")

def main():
    """Main function"""
    print("🔍 Legal Documents PDF Reader")
    print("=" * 50)
    
    # List all PDFs
    pdfs = list_all_pdfs()
    
    if not pdfs:
        print("\n⚠️  No PDF files found in data/Raw folder!")
        print("Please add PDF files to data/Raw and run again.")
        return
    
    # Read info from first PDF as example
    if pdfs:
        first_pdf_path = os.path.join("data/Raw", pdfs[0])
        read_pdf_info(first_pdf_path)
        
        print(f"\n💡 To read other PDFs, modify the script or use:")
        print(f"   read_pdf_info('data/Raw/{pdfs[0]}')")

if __name__ == "__main__":
    main()