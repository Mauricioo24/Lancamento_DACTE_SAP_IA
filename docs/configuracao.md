# Configuration Guide - Lancamento_DACTE

## 📋 Prerequisites

### Operating System
- Windows 10/11 (64-bit)
- Python 3.13 or higher
- Administrative access for installation

### Required Software
- **SAP GUI** (version 7.70 or higher)
- **Microsoft Excel** (to view spreadsheets)
- **Python** with pip

## 🔧 Step-by-Step Installation

### 1. Install Python
```bash
# Download Python 3.13+ from the official website
# https://www.python.org/downloads/

# Verify installation
python --version
pip --version
```

### 2. Install Dependencies
```bash

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure the .env File
```bash
# Create .env in the project root
echo "GROQ_API_KEY=your_groq_key_here" > .env
```

**.env content:**
```env
# Groq API key for AI processing
GROQ_API_KEY=gsk_your_key_here_1234567890

# Other variables (optional)
DEBUG=False
LOG_LEVEL=INFO
```

### 4. SAP GUI Configuration

#### 4.1 Enable Scripting
1. Open **SAP Logon**
2. Go to **Options** → **Accessibility & Scripting**
3. In the **Scripting** tab:
   - ✅ Check **"Enable scripting"**
   - ❌ Uncheck **"Notify when a script attaches to SAP GUI"**
   - ❌ Uncheck **"Notify when a script starts"**

#### 4.2 Configure Connection
1. In **SAP Logon**, create/edit a connection
2. Connection name: **[NOME_CONEXAO_SAP]** (configure conforme seu ambiente)
3. Adjust according to your SAP environment

#### 4.3 Test Connection
```python
# Simple connectivity test
import win32com.client

try:
    sap_gui = win32com.client.GetObject("SAPGUI")
    print("✅ SAP GUI connected successfully!")
except:
    print("❌ Error connecting to SAP GUI")
```

## 📊 Excel Spreadsheet Configuration

### Required Structure
The spreadsheet must have the following columns:

| Column | Description | Example |
|--------|-------------|---------|
| `CTE/Dacte` | CTE/DACTE number | 123456 |
| `NF-EMPRESA` | Company NF number | 789012 |
| `ValorCTE/NFE(R$)` | Total amount | 1500.00 |
| `Pedido de Compra` | Purchase Order number | PO123456 |
| `Provider` | Provider | Transportadora XYZ |
| `Enviado ao Fiscal` | Sent to Finance date | 15/01/2025 |
| `MIRO` | MIRO number (auto-filled) |  |
| `Usuario` | User (auto-filled) |  |
| `Data de Lançamento` | Posting date (auto-filled) |  |

### Sheet Name
- Format: `[MONTH] [YEAR] ` (e.g., "JANUARY 2026", "FEBRUARY 2026")
- The system automatically detects the current month and year
- **Important:** The sheet name must end with a trailing space after the year

### Spreadsheet Location
```python
# Configure o caminho da planilha em src/defs.py
# Exemplo:
ARQUIVO_EXCEL = r"[CAMINHO_BASE]\[NOME_PLANILHA].xlsx"
# Substitua [CAMINHO_BASE] pelo caminho base e [NOME_PLANILHA] pelo nome do arquivo
```

## 📁 Folder Configuration

### PDF Folder Structure
```
[CAMINHO_BASE_PDF]\
├── 01_25 - Janeiro\
│   ├── 123456.pdf
│   ├── 123457.pdf
│   └── ...  
├── 02_25 - Fevereiro\
│   ├── 123458.pdf
│   └── ...
└── ...
```
**Nota:** Configure `CAMINHO_BASE_PDF` em `src/defs.py` conforme a estrutura de pastas do seu ambiente.

### Naming Convention
- **PDFs:** File name must equal the CTE/DACTE number
- **Example:** CTE 123456 → file `123456.pdf`

## 🔑 Groq API Configuration

### 1. Get API Key
1. Go to [console.groq.com](https://console.groq.com)
2. Create an account or log in
3. Generate a new API key
4. Copy the key (format: `gsk_...`)

### 2. Configure in the System
```bash
# Edit .env file
notepad .env

# Add your key
GROQ_API_KEY=gsk_your_key_here_1234567890
```

### 3. Test Connection
```python
# Groq connectivity test
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

try:
    llm = ChatGroq(
        model="meta-llama/llama-4-scout-17b-16e-instruct",
        api_key=os.getenv('GROQ_API_KEY'),
        temperature=0.0
    )
    print("✅ Groq API connected successfully!")
except Exception as e:
    print(f"❌ Error connecting to Groq: {e}")
```

## ⚙️ Advanced Settings

### Additional Environment Variables
```env
# .env file
GROQ_API_KEY=your_key_here
DEBUG=False
LOG_LEVEL=INFO

# Nota: As configurações de caminhos e conexão SAP devem ser ajustadas
# diretamente no arquivo src/defs.py nas constantes:
# - ARQUIVO_EXCEL: caminho da planilha Excel
# - CAMINHO_BASE_PDF: caminho base dos PDFs
# - NOME_CONEXAO_SAP: nome da conexão SAP
# - USUARIO_BOT: nome do usuário para registro
# - CFOP_INTERNO e CFOP_EXTERNO: códigos CFOP conforme necessidade
```

### Performance Settings
```python
# In defs.py - Adjust pauses as needed
py.PAUSE = 0.5  # Pause between PyAutoGUI commands

# In leituraPDF.py - Configure AI model
llm = ChatGroq(
    model="meta-llama/llama-4-scout-17b-16e-instruct",
    temperature=0.0,  # 0.0 = more deterministic
    max_tokens=1000   # Adjust as needed
)
```

## 📝 Logging Configuration

### Log Files Location
The system automatically creates a `logs/` directory in the project root and saves daily log files:
- Format: `logs/log_YYYY-MM-DD.txt`
- One log file per day
- Automatic cleanup of logs older than 2 days

### Log File Structure
```
logs/
├── log_2026-01-15.txt
├── log_2026-01-16.txt
└── log_2026-01-17.txt
```

### How Logging Works
- All `print()` statements are automatically logged with timestamps
- Logs are saved to both console and file simultaneously
- Each execution session records start and end timestamps
- Log files include:
  - Timestamp for each message
  - Processing progress
  - Error messages
  - System status updates

### Customizing Log Directory
To change the log directory, modify `src/index.py`:
```python
from logger import iniciar_logger
import os

# Custom log directory
log_dir = os.path.join(base_path, 'custom_logs')
logger = iniciar_logger(log_dir=log_dir)
```

### Viewing Logs
```bash
# View today's log
type logs\log_2026-01-15.txt

# Or open with a text editor
notepad logs\log_2026-01-15.txt
```

## 🧪 Configuration Test

### Full Test Script
```python
# test_config.py
import os
import sys
from dotenv import load_dotenv

def test_config():
    print("🔍 Testing Lancamento_DACTE configuration...")
    
    # 1. Test .env file
    load_dotenv()
    if os.getenv('GROQ_API_KEY'):
        print("✅ .env file loaded")
    else:
        print("❌ .env file not found or GROQ_API_KEY missing")
        return False
    
    # 2. Test SAP GUI
    try:
        import win32com.client
        sap_gui = win32com.client.GetObject("SAPGUI")
        print("✅ SAP GUI available")
    except:
        print("❌ SAP GUI not available")
        return False
    
    # 3. Test dependencies
    try:
        import pandas as pd
        import pyautogui as py
        from langchain_groq import ChatGroq
        print("✅ Dependencies installed")
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        return False
    
    # 4. Test logger
    try:
        from logger import iniciar_logger
        test_logger = iniciar_logger(log_dir='logs_test')
        test_logger.close()
        print("✅ Logger system OK")
    except Exception as e:
        print(f"❌ Logger error: {e}")
        return False
    
    print("🎉 Configuration OK! System ready to use.")
    return True

if __name__ == "__main__":
    test_config()
```

## 🚨 Troubleshooting

### Error: "GROQ_API_KEY not found"
```bash
# Check if .env exists
ls -la .env

# Check content
cat .env

# Recreate file if needed
echo "GROQ_API_KEY=your_key_here" > .env
```

### Error: "SAP GUI not available"
1. Check if SAP GUI is installed
2. Check if scripting is enabled
3. Restart SAP Logon
4. Check connection name

### Error: "Spreadsheet not found"
1. Check path in `defs.py`
2. Check access permissions
3. Check if file exists
4. Check sheet name

### Error: "PDF not found"
1. Check folder structure
2. Check file naming
3. Check access permissions
4. Check if PDF exists

## 📞 Support

If you encounter issues:
1. Run the test script
2. Check error logs
3. Read the full documentation
4. Contact support

---

**Last updated:** January 2026

