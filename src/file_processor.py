import io
from pypdf import PdfReader
from .logger import logger
from .exceptions import FileProcessingError

class FileProcessor:
    def __init__(self):
        pass

    def process_file(self, uploaded_file):
        """Processes clinical documents (PDF or TXT) and returns extracted text."""
        try:
            filename = uploaded_file.name
            logger.info(f"Processing clinical document: {filename}")
            
            if filename.endswith(".pdf"):
                return self._extract_from_pdf(uploaded_file)
            else:
                # Assuming anything not a PDF is a TXT file for simplicity based on the provided edit.
                # The original code had a more explicit check for 'txt'.
                return uploaded_file.read().decode("utf-8")
        except Exception as e:
            logger.error(f"Failed to process file {uploaded_file.name}: {e}")
            raise FileProcessingError(f"Error reading clinical document: {str(e)}", file_name=uploaded_file.name)

    def _extract_from_pdf(self, uploaded_file):
        """Extracts text content from a PDF file."""
        try:
            reader = PdfReader(uploaded_file)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            
            if not text.strip():
                logger.warning(f"Empty text extracted from PDF: {uploaded_file.name}")
            
            return text
        except Exception as e:
            logger.error(f"PDF Extraction failed for {uploaded_file.name}: {e}")
            raise FileProcessingError(f"PDF text extraction failed: {str(e)}", file_name=uploaded_file.name)
