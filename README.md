# Lancamento_DACTE_Auto - Automação de Processamento DACTE

[![Python](https://img.shields.io/badge/Python-3.13+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Production-brightgreen.svg)]()

## 🎯 Sobre o Projeto

O **Lancamento_DACTE_Auto** é um sistema de automação inteligente que processa Notas Fiscais eletrônicas (NFe) e automatiza a criação de documentos DACTE no sistema SAP. Utiliza Inteligência Artificial para extrair dados de PDFs e automatizar o preenchimento de formulários.

## ✨ Principais Funcionalidades

- 🤖 **Extração inteligente** de dados de PDFs usando IA (Groq API)
- 📊 **Processamento automático** de planilhas Excel
- 🔄 **Automação completa** do SAP (transação MIRO)
- 📎 **Anexação automática** de documentos PDF
- ✅ **Validação de dados** e tratamento de erros
- 📈 **Relatórios de processamento** em tempo real
- 📝 **Sistema de logs** automático com arquivos diários

## 🚀 Início Rápido

### Pré-requisitos
- Python 3.13+
- SAP GUI instalado
- Chave da API Groq

### Instalação
```bash
# Clone o repositório
git clone <url-do-repositorio>
cd Lancamento_DACTE_Auto-main

# Instale as dependências
pip install -r requirements.txt

# Configure o ambiente
echo "GROQ_API_KEY=sua_chave_aqui" > .env
```

### Execução
```bash
# Executar diretamente
python src/index.py

# Ou gerar executável
pyinstaller index.spec
```

## 📋 Estrutura do Projeto

```
Lancamento_DACTE_Auto-main/
├── src/                    # Código fonte
│   ├── index.py           # Arquivo principal
│   ├── defs.py            # Funções de automação
│   ├── leituraPDF.py      # Processamento com IA
│   ├── logger.py          # Sistema de logs
│   └── func.py            # Funções auxiliares
├── tests/                 # Testes
├── docs/                  # Documentação
├── logs/                  # Arquivos de log (criado automaticamente)
└── requirements.txt       # Dependências
```

## 🔧 Tecnologias

- **Python 3.13+** - Linguagem principal
- **PyAutoGUI** - Automação de interface
- **LangChain + Groq** - Processamento com IA
- **Pandas + OpenPyXL** - Manipulação de dados
- **PDFPlumber** - Extração de texto
- **PyInstaller** - Geração de executáveis

## 📖 Documentação

- [📚 Documentação Completa](docs/documentacao_completa.md)
- [🔧 Guia de Configuração](docs/configuracao.md)
- [🐛 Troubleshooting](docs/troubleshooting.md)

## 🎯 Como Funciona

1. **Lê planilha Excel** com dados de CTE/DACTE
2. **Localiza PDFs** correspondentes
3. **Extrai dados** usando IA (Groq API)
4. **Valida informações** extraídas
5. **Abre SAP** e navega para MIRO
6. **Preenche formulários** automaticamente
7. **Salva documento** e copia número MIRO
8. **Atualiza planilha** com resultados
9. **Anexa PDF** ao documento criado

## ⚙️ Configuração

### Arquivo .env
```env
GROQ_API_KEY=sua_chave_groq_aqui
```

### SAP GUI
- Habilitar scripting nas opções
- Configurar conexão SAP (nome configurável em `src/defs.py`)

### Planilha Excel
- Aba com nome do mês + " 2025"
- Colunas: CTE/Dacte, NF-EMPRESA, ValorCTE/NFE(R$), etc.

## 📊 Exemplo de Uso

```python
# O sistema processa automaticamente:
# 1. Linha do Excel: CTE 123456
# 2. Localiza: 123456.pdf
# 3. Extrai dados com IA
# 4. Cria MIRO no SAP
# 5. Atualiza planilha com MIRO gerado
```

## 🛠️ Desenvolvimento

### Estrutura de Dados
- **Entrada:** Planilha Excel + PDFs
- **Processamento:** IA + Automação SAP
- **Saída:** MIROs criados + Planilha atualizada

### Validações
- CNPJ do tomador (conforme configuração do sistema)
- Formato de dados extraídos
- Conectividade com SAP
- Existência de arquivos

## 📈 Monitoramento

O sistema exibe em tempo real:
- ✅ Linhas processadas com sucesso
- ⚠️ Linhas com erro
- 📊 Total processado
- ⏱️ Tempo de execução

### Sistema de Logs
- 📝 **Logs automáticos** salvos em arquivos diários (`logs/log_YYYY-MM-DD.txt`)
- 🕐 **Timestamps** em todas as mensagens
- 🗑️ **Limpeza automática** de logs antigos (mantém apenas 2 dias)
- 📋 **Log completo** de todas as execuções incluindo início, progresso e fim

## 🔒 Segurança

- Chaves de API em arquivo .env
- Dados sensíveis não expostos
- Validação de permissões
- Backup automático de planilhas

## 🚀 Roadmap

- [ ] Interface gráfica
- [x] Sistema de logs robusto ✅
- [ ] Processamento paralelo
- [ ] Validações avançadas
- [ ] Suporte a múltiplos formatos

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch (`git checkout -b feature/nova-funcionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/nova-funcionalidade`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para detalhes.

## 📞 Suporte

- 📖 Docs: [Documentação Completa](docs/documentacao_completa.md)
- 🐛 Issues: Abra uma issue no repositório do projeto

---

**Desenvolvido por Mauricio Rezende**
