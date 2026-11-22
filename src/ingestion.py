
import fitz

from src.config import RAW_DOCUMENTS_DIR


def load_documents() -> list[dict]:

    documents = []

    pdf_files = list(RAW_DOCUMENTS_DIR.glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError(
            f"No PDF files found in {RAW_DOCUMENTS_DIR}"
        )

    for pdf_path in pdf_files:

        try:
            with fitz.open(pdf_path) as pdf:

                for page_number, page in enumerate(pdf, start=1):

                    text = page.get_text("text").strip()

                    if not text:
                        print(
                            f"Warning: Empty text in "
                            f"{pdf_path.name}, page {page_number}"
                        )

                    documents.append({
                        "document_name": pdf_path.name,
                        "page_number": page_number,
                        "text": text
                    })

        except Exception as error:
            print(f"Failed to process {pdf_path.name}: {error}")

    if not documents:
        raise ValueError("No pages were successfully processed.")

    return documents
