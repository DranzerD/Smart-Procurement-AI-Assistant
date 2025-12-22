"""Enhanced PDF text extraction with better error handling and logging."""

import sys
from pathlib import Path
from typing import Optional
import logging

try:
    from PyPDF2 import PdfReader
except ImportError:
    print("PyPDF2 not installed. Please install it with 'pip install PyPDF2'.", file=sys.stderr)
    sys.exit(1)


class PDFExtractor:
    """Extract text from PDF files with robust error handling."""
    
    def __init__(self, log_level: int = logging.INFO):
        """Initialize PDF extractor.
        
        Args:
            log_level: Logging level
        """
        self.logger = logging.getLogger(__name__)
        self.logger.setLevel(log_level)
        
        if not self.logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)
    
    def extract(self, pdf_path: Path, out_path: Path, encoding: str = 'utf-8') -> None:
        """Extract text from PDF and save to file.
        
        Args:
            pdf_path: Path to PDF file
            out_path: Path to save extracted text
            encoding: Text encoding for output file
            
        Raises:
            FileNotFoundError: If PDF file doesn't exist
            ValueError: If file is not a valid PDF
        """
        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF file not found: {pdf_path}")
        
        if pdf_path.suffix.lower() != '.pdf':
            raise ValueError(f"File is not a PDF: {pdf_path}")
        
        self.logger.info(f"Extracting text from {pdf_path}")
        
        try:
            reader = PdfReader(str(pdf_path))
            num_pages = len(reader.pages)
            self.logger.info(f"PDF has {num_pages} pages")
            
            texts = []
            for i, page in enumerate(reader.pages):
                try:
                    text = page.extract_text() or ""
                    texts.append(text)
                    self.logger.debug(f"Extracted {len(text)} characters from page {i+1}")
                except Exception as e:
                    error_msg = f"\n[[Page {i+1} extraction error: {e}]]\n"
                    texts.append(error_msg)
                    self.logger.warning(f"Error extracting page {i+1}: {e}")
            
            # Save to file
            out_path.parent.mkdir(parents=True, exist_ok=True)
            full_text = "\n\n".join(texts)
            out_path.write_text(full_text, encoding=encoding)
            
            self.logger.info(f"Successfully extracted {len(full_text)} characters to {out_path}")
            
        except Exception as e:
            self.logger.error(f"Failed to extract PDF: {e}")
            raise


def main():
    """Main entry point for PDF extraction script."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Extract text from PDF files",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    parser.add_argument(
        'pdf_path',
        type=Path,
        help='Path to PDF file'
    )
    parser.add_argument(
        'output_path',
        type=Path,
        help='Path to save extracted text'
    )
    parser.add_argument(
        '--encoding',
        default='utf-8',
        help='Text encoding for output file (default: utf-8)'
    )
    parser.add_argument(
        '--verbose',
        action='store_true',
        help='Enable verbose logging'
    )
    
    args = parser.parse_args()
    
    log_level = logging.DEBUG if args.verbose else logging.INFO
    extractor = PDFExtractor(log_level=log_level)
    
    try:
        extractor.extract(args.pdf_path, args.output_path, args.encoding)
        print(f"✓ Extracted text to {args.output_path}")
    except Exception as e:
        print(f"✗ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
