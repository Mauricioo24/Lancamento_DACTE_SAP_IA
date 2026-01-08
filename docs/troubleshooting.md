# Lancamento_DACTE - Troubleshooting Guide

## 🚨 Common Problems and Solutions

### 1. Configuration Errors

#### ❌ "GROQ_API_KEY not found"
**Symptom:**
```
ERROR: GROQ_API_KEY not found in .env file
```

**Cause:** Missing .env file or incorrect key

**Solution:**
```bash
# 1. Check if file exists
ls -la .env

# 2. Create file if it doesn't exist
echo "GROQ_API_KEY=your_key_here" > .env

# 3. Check content
cat .env
```

#### ❌ ".env file not found"
**Symptom:**
```
ERROR: .env file not found at: [path]
```

**Cause:** .env file is not in the correct folder

**Solution:**
1. Check if it's in the project root folder
2. Create .env file in the correct folder
3. Check access permissions

### 2. SAP Errors

#### ❌ "SAP GUI not available"
**Symptom:**
```
Error connecting to SAP GUI
```

**Cause:** SAP GUI not installed or scripting disabled

**Solution:**
1. **Install SAP GUI:**
   - Download from SAP official site
   - Install version 7.70 or higher

2. **Enable Scripting:**
   - SAP Logon → Options → Accessibility & Scripting
   - Check "Enable scripting"
   - Uncheck notifications

3. **Test connectivity:**
```python
import win32com.client
try:
    sap_gui = win32com.client.GetObject("SAPGUI")
    print("✅ SAP GUI OK")
except:
    print("❌ SAP GUI not available")
```

#### ❌ "SAP connection not found"
**Symptom:**
```
Error opening SAP connection
```

**Cause:** Incorrect connection name

**Solution:**
1. Check connection name in SAP Logon
2. Adjust in `src/defs.py`:
```python
# Configure a constante NOME_CONEXAO_SAP no início do arquivo
NOME_CONEXAO_SAP = "[NOME_CONEXAO_SAP]"
# ...
connection = application.OpenConnection(NOME_CONEXAO_SAP, True)
```

#### ❌ "SAP window does not maximize"
**Symptom:** SAP opens but does not maximize

**Solution:**
```python
# Add in abrir_sap()
time.sleep(5)  # Wait longer
janela = desktop.window(title_re=".*SAP Easy Access.*")
if janela.exists():
    janela.maximize()
```

### 3. File Errors

#### ❌ "Excel spreadsheet not found"
**Symptom:**
```
FileNotFoundError: [Errno 2] No such file or directory
```

**Cause:** Incorrect spreadsheet path

**Solution:**
1. Check path in `src/defs.py`:
```python
# Configure a constante ARQUIVO_EXCEL no início do arquivo
ARQUIVO_EXCEL = r"[CAMINHO_BASE]\[NOME_PLANILHA].xlsx"
```

2. Check if file exists:
```python
import os
if os.path.exists(arquivo_excel):
    print("✅ Spreadsheet found")
else:
    print("❌ Spreadsheet not found")
```

#### ❌ "PDF not found"
**Symptom:**
```
PDF not found for CTE: 123456
```

**Cause:** Incorrect folder structure or naming

**Solution:**
1. Check folder structure:
```
[CAMINHO_BASE_PDF]\
└── 01_25 - Janeiro\
    └── 123456.pdf
```
**Nota:** Configure `CAMINHO_BASE_PDF` em `src/defs.py` conforme sua estrutura de pastas.

2. Check naming:
- PDF file name must exactly match the CTE number
- Example: CTE 123456 → file `123456.pdf`

3. Check access permissions

#### ❌ "Excel sheet not found"
**Symptom:**
```
KeyError: 'JANEIRO 2025'
```

**Cause:** Incorrect sheet name

**Solution:**
1. Check the sheet name in the spreadsheet
2. Adjust format in `defs.py`:
```python
mes = datetime.now().strftime('%B').title().upper()
# Result: "JANEIRO", "FEVEREIRO", etc.
```

### 4. Processing Errors

#### ❌ "Incorrect CNPJ"
**Symptom:**
```
Service taker CNPJ is not the expected CNPJ
```

**Cause:** CNPJ extracted from PDF does not match the expected CNPJ configured in the system

**Solution:**
1. Check if the PDF is correct
2. Verify AI data extraction
3. Adjust validation if needed:
```python
# Configure o CNPJ de validação em src/index.py
CNPJ_VALIDACAO = "[CNPJ_VALIDACAO]"  # Substitua pelo CNPJ esperado
if tomador_servico != CNPJ_VALIDACAO:
    print(f"Found CNPJ: {tomador_servico}, Expected: {CNPJ_VALIDACAO}")
    # Continue or stop as needed
```

#### ❌ "Incorrect extracted data"
**Symptom:** Poorly formatted or missing data

**Solution:**
1. Check the AI prompt in `leituraPDF.py`
2. Adjust the extraction template
3. Test with a specific PDF:
```python
# Manual test
pdf_data = leituraPDF("path/to/pdf.pdf")
print(pdf_data)
```

#### ❌ "Excel permission error"
**Symptom:**
```
PermissionError: [Errno 13] Permission denied
```

**Cause:** Spreadsheet open or no write permission

**Solution:**
1. Close the Excel spreadsheet
2. Check folder permissions
3. Run as administrator if needed

### 5. AI Errors

#### ❌ "Groq API not responding"
**Symptom:**
```
groq.GroqError: API key invalid
```

**Cause:** Invalid or expired API key

**Solution:**
1. Check the key in the .env file
2. Generate a new key in Groq console
3. Test connectivity:
```python
from langchain_groq import ChatGroq
llm = ChatGroq(api_key="your_key", model="meta-llama/llama-4-scout-17b-16e-instruct")
```

#### ❌ "Password-protected PDF"
**Symptom:**
```
PDFPasswordIncorrect
```

**Solution:**
```python
# In leituraPDF.py
with pdfplumber.open(pdf_path, password="password") as pdf:
    # process PDF
```

### 6. Execution Errors

#### ❌ "PyInstaller does not generate executable"
**Symptom:**
```
ModuleNotFoundError: No module named 'pydantic'
```

**Solution:**
1. Use custom hook:
```python
# hook-pydantic.py
from PyInstaller.utils.hooks import collect_all
datas, binaries, hiddenimports = collect_all('pydantic')
```

2. Include in .spec:
```python
a = Analysis(
    ['index.py'],
    datas=[('.env', '.')],
    hiddenimports=['pydantic', 'langchain_groq']
)
```

#### ❌ "Executable does not work on another machine"
**Symptom:** Dependency or missing file errors

**Solution:**
1. Include .env file in the build
2. Use relative paths
3. Test on a clean machine

### 7. Debug and Logs

#### View Log Files
The system automatically creates log files in the `logs/` directory:
```bash
# View today's log file
type logs\log_YYYY-MM-DD.txt

# View last few lines
powershell Get-Content logs\log_YYYY-MM-DD.txt -Tail 50
```

#### Log File Information
- Location: `logs/log_YYYY-MM-DD.txt`
- Format: One file per day
- Content: All console output with timestamps
- Retention: Logs older than 2 days are automatically removed

#### Common Log Messages
```
[2026-01-15 14:30:25] INÍCIO DA EXECUÇÃO DA AUTOMAÇÃO
[2026-01-15 14:30:26] Processando linha 1 de 10...
[2026-01-15 14:30:27] A Nf que esta sendo processada é: 123456
[2026-01-15 14:30:28] SAP detectado. Ativando janela...
[2026-01-15 14:35:30] Linha processada com sucesso. MIRO: 5000123456
[2026-01-15 14:40:25] FIM DA EXECUÇÃO DA AUTOMAÇÃO
```

#### Log Directory Not Created
If the `logs/` directory is not created automatically:
1. Check write permissions in the project directory
2. Verify the path in `src/index.py`
3. Manually create the directory if needed

#### Check System State
```python
def debug_system():
    print("=== SYSTEM DEBUG ===")
    print(f"Python: {sys.version}")
    print(f".env file: {os.path.exists('.env')}")
    print(f"Spreadsheet: {os.path.exists(arquivo_excel)}")
    print(f"SAP GUI: {verificar_sap_aberto()}")
    print("===================")
```

### 8. Diagnostic Scripts

#### Full System Test
```python
# test_system.py
import os
import sys
from dotenv import load_dotenv

def test_full():
    print("🔍 Full Test of Lancamento_DACTE System")
    print("=" * 50)
    
    # 1. Python and dependencies
    print(f"Python: {sys.version}")
    
    # 2. .env file
    load_dotenv()
    if os.getenv('GROQ_API_KEY'):
        print("✅ .env file OK")
    else:
        print("❌ .env file FAILED")
    
    # 3. SAP GUI
    try:
        import win32com.client
        sap_gui = win32com.client.GetObject("SAPGUI")
        print("✅ SAP GUI OK")
    except:
        print("❌ SAP GUI FAILED")
    
    # 4. Main dependencies
    deps = ['pandas', 'pyautogui', 'langchain_groq', 'pdfplumber']
    for dep in deps:
        try:
            __import__(dep)
            print(f"✅ {dep} OK")
        except:
            print(f"❌ {dep} FAILED")
    
    # 5. Working files
    files = [arquivo_excel, "src/index.py", "src/defs.py"]
    for f in files:
        if os.path.exists(f):
            print(f"✅ {f} OK")
        else:
            print(f"❌ {f} FAILED")
    
    print("=" * 50)
    print("Test completed!")

if __name__ == "__main__":
    test_full()
```

## 📞 Additional Support

### Information for Support
When reporting issues, include:
1. **Full error message**
2. **System logs**
3. **Python version**
4. **Operating system**
5. **Steps to reproduce**

### Contacts
- 📖 Documentation: Consulte a documentação completa do projeto
- 🐛 GitHub Issues: Abra uma issue no repositório do projeto

---

**Last updated:** January 2025
