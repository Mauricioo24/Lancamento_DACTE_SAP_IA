# Lancamento_DACTE - Documentation

Welcome to the complete documentation of **Lancamento_DACTE**, an intelligent automation system for processing Brazilian electronic invoices (NFe) and creating DACTE documents in SAP.

## 📚 Documentation Index

### 🚀 [Getting Started](README.md)
- Project overview
- Installation and basic setup
- First steps

### 📖 [Full Documentation](documentacao_completa.md)
- Detailed system architecture
- Explanation of all modules
- Full processing flow
- Data structure and validations

### ⚙️ [Configuration Guide](configuracao.md)
- System prerequisites
- Step-by-step installation
- SAP GUI configuration
- Groq API configuration
- Spreadsheets and folders structure

### 🛠️ [Troubleshooting](troubleshooting.md)
- Common problems and solutions
- Configuration errors
- SAP and file issues
- Diagnostic scripts

## 🎯 What is Lancamento_DACTE?

**Lancamento_DACTE** is an automation system that:

- 🤖 **Extracts data** from NFe PDFs using Artificial Intelligence
- 📊 **Processes Excel spreadsheets** automatically
- 🔄 **Automates** filling SAP forms (MIRO)
- 📎 **Attaches PDF documents** to created records
- ✅ **Validates data** and handles errors automatically

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Configure environment
echo "GROQ_API_KEY=your_key_here" > .env

# 3. Run the system
python src/index.py
```

## 📋 Prerequisites

- **Python 3.13+**
- **SAP GUI** installed
- **Groq API key**
- **Excel spreadsheet** with CTE/DACTE data
- **PDFs** of the invoices

## 🔧 Key Technologies

- **Python 3.13+** - Main language
- **PyAutoGUI** - UI automation
- **LangChain + Groq** - AI processing
- **Pandas + OpenPyXL** - Data manipulation
- **PDFPlumber** - Text extraction
- **PyInstaller** - Executable generation

## 📞 Support

- 📖 **Docs:** Esta documentação
- 🐛 **Issues:** Abra uma issue no repositório do projeto

---

**Version:** 2.4 | **Last updated:** January 2026