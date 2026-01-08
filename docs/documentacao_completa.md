# Lancamento_DACTE - Complete Documentation

## 📋 Overview

**Lancamento_DACTE** is an automation system designed to automatically process Brazilian electronic invoices (NFe) and create DACTE documents in SAP. The system uses Artificial Intelligence (AI) to extract information from NFe PDFs and automate form filling in SAP.

## 🎯 Goal

Automate the process of:
1. **Reading Excel spreadsheets** with CTE/DACTE data
2. **Extracting data from PDFs** of invoices using AI
3. **Automatically filling** SAP forms (MIRO transaction)
4. **Attaching PDF documents** to created records
5. **Updating the spreadsheet** with generated MIRO numbers

## 🏗️ System Architecture

```
Lancamento_DACTE_Auto-main/
├── src/                    # Main source code
│   ├── index.py           # Main file and processing loop
│   ├── defs.py            # SAP automation and Excel functions
│   ├── leituraPDF.py      # PDF processing with AI
│   ├── logger.py          # Logging system
│   ├── func.py            # Helper automation functions
│   ├── hook-pydantic.py   # PyInstaller hook
│   └── pydantic_compat.py # Pydantic compatibility
├── tests/                 # Tests
├── docs/                  # Documentation
├── logs/                  # Log files (created automatically)
├── requirements.txt       # Python dependencies
└── .gitignore            # Git ignored files
```

## 🔧 Technologies Used

### **Language and Framework**
- **Python 3.13+**
- **PyInstaller** (for generating executables)

### **Automation and UI**
- **PyAutoGUI** - UI automation
- **PyWinAuto** - Windows window control
- **Win32COM** - SAP GUI integration

### **Data Processing**
- **Pandas** - Excel spreadsheet manipulation
- **OpenPyXL** - Excel file read/write
- **PDFPlumber** - Text extraction from PDFs

### **Artificial Intelligence**
- **LangChain** - Framework for AI applications
- **Groq API** - Language model (Llama 4 Scout)
- **Pydantic** - Data validation

### **Other Dependencies**
- **Python-dotenv** - Environment variables management
- **PyPerclip** - Clipboard management

## 📁 Detailed File Structure

### **src/index.py** - Main File
**Purpose:** Controls the main processing flow

**Main functions:**
- `processar_linha()` - Processes an individual Excel row
- `main()` - Main loop that processes all rows

**Execution flow:**
1. Loads environment variables (.env)
2. Checks if there are rows to process in Excel
3. For each row:
   - Collects data from the spreadsheet
   - Finds the corresponding PDF
   - Extracts data from the PDF using AI
   - Validates data (service taker CNPJ)
   - Opens/activates SAP
   - Fills MIRO form
   - Saves and copies MIRO number
   - Updates Excel spreadsheet
   - Attaches PDF to the record

### **src/defs.py** - Automation Functions
**Purpose:** Contains all SAP automation and Excel manipulation functions

**Function categories:**

#### **Excel Handling:**
- `coletar_dados()` - Reads data from the Excel spreadsheet
- `preencher_excel()` - Updates spreadsheet with generated MIRO
- `verificar_mais_linhas()` - Checks if there are more rows to process

#### **PDF Processing:**
- `encontrar_pdf()` - Locates PDF file by invoice number

#### **SAP Control:**
- `verificar_sap_aberto()` - Checks if SAP is running
- `abrir_sap()` - Starts SAP and opens connection
- `ativar_sap()` - Activates SAP window
- `entrar_miro()` - Navigates to MIRO transaction

#### **SAP Form Filling:**
- `basic_data()` - Fills basic data
- `details()` - Fills details tab
- `withholding_tax()` - Fills tax tab
- `page_NF()` - Fills invoice data
- `nfe_data()` - Fills NFe data
- `simulate_and_save()` - Simulates and saves document
- `copy_miro()` - Copies generated MIRO number
- `anexar_pdf()` - Attaches PDF to the document

### **src/leituraPDF.py** - AI Processing
**Purpose:** Extracts data from PDFs using Artificial Intelligence

**Process:**
1. **Text extraction** from PDF using PDFPlumber
2. **AI processing** using Groq API (Llama 4 Scout)
3. **Validation and formatting** of extracted data
4. **Structured return** in JSON format

**Extracted data:**
- Issue date
- NF series
- Sender/recipient UF and ZIP code
- Authorization protocol
- Access key
- Service taker CNPJ

### **src/func.py** - Helper Functions
**Purpose:** Utility functions for automation

**Functions:**
- `press(tecla, qtd)` - Presses a key multiple times
- `hotkey(tecla1, tecla2, qtd)` - Executes a hotkey combination multiple times

### **src/logger.py** - Logging System
**Purpose:** Manages application logging with automatic file management

**Key Features:**
- Creates one log file per day (format: `log_YYYY-MM-DD.txt`)
- Automatically removes logs older than 2 days
- Redirects all `print()` statements to both console and log file
- Timestamps all log entries
- Records execution start and end

**Main Components:**
- `Logger` class - Main logging class
  - `__init__(log_dir)` - Initializes logger with specified directory
  - `write(texto)` - Writes to both console and log file
  - `close()` - Closes log file and restores stdout
  - `_limpar_logs_antigos()` - Removes logs older than 2 days
  - `_registrar_inicio()` - Records execution start
  - `_registrar_fim()` - Records execution end

- `iniciar_logger(log_dir)` - Helper function to initialize logger
  - Returns configured Logger instance
  - Redirects sys.stdout to logger

**Usage:**
```python
from logger import iniciar_logger
import os

# Initialize logger (creates 'logs' directory automatically)
logger = iniciar_logger(log_dir=os.path.join(base_path, 'logs'))

# All print() statements are automatically logged
print("This message appears in both console and log file")

# Close logger when done
logger.close()
```

**Log File Location:**
- Default: `logs/` directory in project root
- Format: `logs/log_YYYY-MM-DD.txt`
- Automatic cleanup: Logs older than 2 days are removed

### **Compatibility Files**
- **hook-pydantic.py** - Hook to include Pydantic in PyInstaller
- **pydantic_compat.py** - Compatibility with older Pydantic imports

## ⚙️ Setup and Installation

### **Prerequisites**
1. **Python 3.13+** installed
2. **SAP GUI** installed on the system
3. **Access to SAP system** with valid credentials
4. **Groq API key** for AI processing

### **Installation**
```bash
# Clone the repository
git clone <repository-url>
cd sapIA

# Install dependencies
pip install -r requirements.txt

# Configure .env file
echo "GROQ_API_KEY=your_key_here" > .env
```

### **.env Configuration**
```env
GROQ_API_KEY=your_groq_key_here
```

### **SAP Configuration**
1. **Enable Scripting** in SAP GUI:
   - Options → Accessibility & Scripting → Scripting
   - Check "Enable scripting"
   - Uncheck "Notify when a script attaches to SAP GUI"

2. **Configure connection** in SAP Logon:
   - Connection name: "[NOME_CONEXAO_SAP]" (configure conforme seu ambiente)
   - Adjust according to your environment
   - Atualize a constante `NOME_CONEXAO_SAP` em `src/defs.py`

## 🚀 How to Use

### **Normal Execution**
```bash
python src/index.py
```

### **Executable Generation**
```bash
# Generate .spec file
pyi-makespec src/index.py

# Build executable
pyinstaller index.spec
```

### **Required Data Structure**

#### **Excel Spreadsheet:**
- **Sheet:** Current month name + current year (e.g., "JANUARY 2026", "FEBRUARY 2026")
- Format: `[MONTH] [YEAR] ` (with trailing space)
- The system automatically detects the current month and year
- **Required columns:**
  - `CTE/Dacte` - CTE/DACTE number
  - `NF-EMPRESA` - Company NF number
  - `ValorCTE/NFE(R$)` - Total amount
  - `Pedido de Compra` - Purchase order (PO) number
  - `Provider` - Provider
  - `Enviado ao Fiscal` - Sent to Finance date
  - `MIRO` - MIRO number (auto-filled)
  - `Usuario` - User (auto-filled)
  - `Data de Lançamento` - Posting date (auto-filled)

#### **PDF Folder Structure:**
```
[CAMINHO_BASE_PDF]\
└── 0X_25 - Month\
    └── [PDF files named = CTE/DACTE number]
```
**Nota:** Configure `CAMINHO_BASE_PDF` em `src/defs.py` conforme sua estrutura de pastas.

## 🔄 Processing Flow

### **1. Initialization**
- Initializes logging system
- Loads .env configurations
- Checks SAP connectivity
- Reads Excel spreadsheet

### **2. For each Excel row:**
1. **Data collection** from spreadsheet
2. **Locate corresponding PDF**
3. **Extract data** from PDF using AI
4. **Validate** extracted data
5. **Open/activate** SAP
6. **Navigate** to MIRO transaction
7. **Fill** all form tabs
8. **Simulate and save** the document
9. **Copy** the generated MIRO number
10. **Update** the Excel spreadsheet
11. **Attach** the PDF to the document

### **3. Finalization**
- Shows processing summary
- Saves spreadsheet changes

## 🛠️ Maintenance and Troubleshooting

### **Common Issues**

#### **GROQ_API_KEY error**
```
groq.GroqError: The api_key client option must be set
```
**Solution:** Check if .env exists and contains the correct key

#### **SAP does not open**
**Solution:** 
- Check if SAP GUI is installed
- Verify scripting settings
- Check connection name in SAP Logon

#### **PDF not found**
**Solution:**
- Verify folder structure
- Check PDF file name
- Check access permissions

#### **Excel permission error**
**Solution:**
- Close the Excel spreadsheet before running
- Check write permissions on the folder

### **Logs and Debug**
- The system automatically logs all output to daily log files
- Log files are stored in the `logs/` directory
- Format: `log_YYYY-MM-DD.txt` (one file per day)
- All console output is automatically saved to log files with timestamps
- Logs older than 2 days are automatically removed
- Log files include:
  - Execution start/end timestamps
  - All print() statements with timestamps
  - Processing progress
  - Error messages
  - System status messages

**Example log entry:**
```
[2026-01-15 14:30:25] Iniciando processamento automático das linhas do Excel...
[2026-01-15 14:30:26] Processando linha 1 de 10...
[2026-01-15 14:30:27] A Nf que esta sendo processada é: 123456
```

## 📊 Monitoring

### **Processing Metrics**
- Successfully processed rows
- Skipped rows (errors)
- Total rows handled
- Processing time per row

### **Automatic Validations**
- Service taker CNPJ (must match the configured expected CNPJ)
- Format of data extracted from PDF
- SAP connectivity
- Existence of PDF files

## 🔒 Security

### **Sensitive Data**
- Groq API key stored in .env
- SAP credentials managed by the system
- Spreadsheet data not exposed in logs

### **Recommendations**
- Keep .env file out of version control
- Use proper permissions for working folders
- Regularly back up the Excel spreadsheet

## 🚀 Future Improvements

### **Planned Features**
- Configuration GUI
- More robust logging system
- Additional data validations
- Support for multiple PDF formats
- Optimized batch processing

### **Optimizations**
- Cache for extracted data
- Parallel processing
- Automatic retries on failures
- Pre-validation of data

## 📞 Support

For issues or questions:
1. Check error logs in the console
2. Consult this documentation
3. Verify system configurations
4. Contact the development team

---

**Version:** 2.4 
**Last updated:** January 2026  
**Developer:** Mauricio Rezende
