import PyPDF2

def extract_text_from_pdf(pdf_path):
    """
    Извлекает текст из PDF-файла и сохраняет его в виде строки.
    
    Args:
    - pdf_path: путь к PDF-файлу
    
    Returns:
    - строка с извлеченным текстом
    """
    try:
        with open(pdf_path, 'rb') as f:
            pdf_reader = PyPDF2.PdfFileReader(f)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text()
            return text
    except Exception as e:
        print(f"Ошибка при извлечении текста из PDF-файла: {e}")
        return ""
