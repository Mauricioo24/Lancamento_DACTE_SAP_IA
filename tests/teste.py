import pdfplumber       

# Configure o caminho do PDF que deseja testar
pdf_path = r"[CAMINHO_DO_PDF]\arquivo_teste.pdf"

# Se o PDF tiver senha, configure aqui
SENHA_PDF = None  # ou "senha_do_pdf" se necessário

texto = ""
try:
    if SENHA_PDF:
        with pdfplumber.open(pdf_path, password=SENHA_PDF) as pdf:
            for page in pdf.pages:
                texto += page.extract_text()
    else:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                texto += page.extract_text()
    
    print(texto)
except FileNotFoundError:
    print(f"Erro: Arquivo não encontrado em {pdf_path}")
except Exception as e:
    print(f"Erro ao processar PDF: {e}")