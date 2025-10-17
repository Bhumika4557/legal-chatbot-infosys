import PyPDF2
import os

def read_pdf(pdf_path):
    """PDF se text nikalo"""
    print(f"\n📖 Reading: {pdf_path}")
    
    try:
        with open(pdf_path, 'rb') as file:
            pdf = PyPDF2.PdfReader(file)
            total_pages = len(pdf.pages)
            
            print(f"✅ Total Pages: {total_pages}")
            
            # First page ka text dikhao
            first_page = pdf.pages[0].extract_text()
            print(f"\n--- First Page Preview ---")
            print(first_page[:500])  # First 500 characters
            print("...")
            
    except Exception as e:
        print(f"❌ Error: {e}")

def list_all_pdfs():
    """Data/Raw folder mein kitne PDFs hain?"""
    raw_folder = "data/Raw"
    
    if not os.path.exists(raw_folder):
        print(f"❌ Folder '{raw_folder}' nahi mila!")
        return
    
    pdfs = [f for f in os.listdir(raw_folder) if f.endswith('.pdf')]
    
    print(f"\n📚 Found {len(pdfs)} PDF files in data/Raw:")
    for i, pdf in enumerate(pdfs, 1):
        print(f"  {i}. {pdf}")
    
    return pdfs

# Test karo
if __name__ == "__main__":
    print("🔍 Checking PDF files...\n")
    pdfs = list_all_pdfs()
    
    # Example: First PDF read karo
    if pdfs:
        first_pdf = f"data/Raw/{pdfs[0]}"
        read_pdf(first_pdf)