import sys
from pathlib import Path

try:
    from PyPDF2 import PdfReader
except ImportError:
    print("PyPDF2 not installed. Please install it with 'pip install PyPDF2'.", file=sys.stderr)
    sys.exit(1)

def extract(pdf_path: Path, out_path: Path) -> None:
    reader = PdfReader(str(pdf_path))
    texts = []
    for i, page in enumerate(reader.pages):
        try:
            texts.append(page.extract_text() or "")
        except Exception as e:
            texts.append(f"\n[[Page {i+1} extraction error: {e}]]\n")
    out_path.write_text("\n\n".join(texts), encoding="utf-8")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python extract_pdf_text.py <pdf_path> <out_txt_path>")
        sys.exit(2)
    pdf = Path(sys.argv[1])
    out = Path(sys.argv[2])
    out.parent.mkdir(parents=True, exist_ok=True)
    extract(pdf, out)
    print(f"Extracted text to {out}")
