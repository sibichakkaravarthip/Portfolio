import sys

try:
    import PyPDF2
    def extract(path):
        with open(path, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            return "".join([p.extract_text() for p in reader.pages])
    
    print("--- CLOUD CV ---")
    print(extract("Cloud_CV.pdf"))
    print("\n--- FULLSTACK CV ---")
    print(extract("fullstackco.pdf"))
except Exception as e:
    print("Error:", e)
