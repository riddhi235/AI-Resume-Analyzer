
from pypdf import PdfReader


def extract_text_from_pdf(file):

    try:
        reader = PdfReader(file)

        text = ""

        for page in reader.pages:
            page_text = page.extract_text() or ""
            text += page_text + "\n"

        text = text.strip()

        print("PDF PAGES:", len(reader.pages))
        print("EXTRACTED TEXT LENGTH:", len(text))
        print("EXTRACTED TEXT PREVIEW:", repr(text[:1000]))

        return text

    except Exception as e:
        print("PDF EXTRACTION ERROR:", str(e))
        return ""
