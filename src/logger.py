import os
import sys
from datetime import datetime, timedelta
from pathlib import Path


class Logger:
    """
    Classe para gerenciar logs diários da aplicação.
    - Cria um arquivo de log por dia
    - Mantém apenas os logs dos últimos 2 dias
    - Remove automaticamente logs mais antigos
    """
    
    def __init__(self, log_dir='logs'):
        """
        Inicializa o logger.
        
        Args:
            log_dir: Diretório onde os logs serão salvos
        """
        # Define o diretório de logs
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(exist_ok=True)
        
        # Data atual para nomear o arquivo
        self.data_atual = datetime.now().strftime('%Y-%m-%d')
        self.arquivo_log = self.log_dir / f'log_{self.data_atual}.txt'
        
        # Salva referência ao stdout original
        self.stdout_original = sys.stdout
        
        # Abre o arquivo de log em modo append
        self.log_file = open(self.arquivo_log, 'a', encoding='utf-8')
        
        # Flag para controlar se já foi fechado
        self.fechado = False
        
        # Limpa logs antigos
        self._limpar_logs_antigos()
        
        # Registra início da execução
        self._registrar_inicio()
    
    def _limpar_logs_antigos(self):
        """
        Remove arquivos de log com mais de 2 dias.
        Mantém apenas os logs dos últimos 2 dias.
        """
        try:
            hoje = datetime.now().date()
            
            # Itera sobre todos os arquivos de log
            for arquivo in self.log_dir.glob('log_*.txt'):
                try:
                    # Extrai a data do nome do arquivo (formato: log_YYYY-MM-DD.txt)
                    nome_arquivo = arquivo.stem  # Remove a extensão
                    data_str = nome_arquivo.replace('log_', '')
                    data_arquivo = datetime.strptime(data_str, '%Y-%m-%d').date()
                    
                    # Calcula a diferença em dias
                    diferenca_dias = (hoje - data_arquivo).days
                    
                    # Remove arquivos com mais de 2 dias
                    if diferenca_dias > 2:
                        arquivo.unlink()
                        print(f'Log antigo removido: {arquivo.name}', file=self.stdout_original)
                except (ValueError, OSError) as e:
                    # Se houver erro ao processar o arquivo, ignora e continua
                    continue
        except Exception as e:
            # Se houver qualquer erro na limpeza, não interrompe a execução
            print(f'Aviso: Erro ao limpar logs antigos: {e}', file=self.stdout_original)
    
    def _registrar_inicio(self):
        """Registra o início da execução no arquivo de log."""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        separador = '=' * 80
        mensagem = f'\n{separador}\n'
        mensagem += f'[{timestamp}] INÍCIO DA EXECUÇÃO DA AUTOMAÇÃO\n'
        mensagem += f'{separador}\n'
        
        self.log_file.write(mensagem)
        self.log_file.flush()
        
        # Também exibe no console
        print(mensagem, end='', file=self.stdout_original)
    
    def _registrar_fim(self):
        """Registra o fim da execução no arquivo de log."""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        separador = '=' * 80
        mensagem = f'\n{separador}\n'
        mensagem += f'[{timestamp}] FIM DA EXECUÇÃO DA AUTOMAÇÃO\n'
        mensagem += f'{separador}\n'
        
        self.log_file.write(mensagem)
        self.log_file.flush()
        
        # Também exibe no console
        print(mensagem, end='', file=self.stdout_original)
    
    def write(self, texto):
        """
        Método chamado quando há um print().
        Redireciona a saída tanto para o console quanto para o arquivo de log.
        """
        # Se o texto não estiver vazio (sem contar newlines)
        if texto.strip():
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            linha_log = f'[{timestamp}] {texto}'
            
            # Escreve no arquivo de log
            self.log_file.write(linha_log)
            self.log_file.flush()
        
        # Escreve no console original
        self.stdout_original.write(texto)
        self.stdout_original.flush()
    
    def flush(self):
        """Força a escrita do buffer."""
        self.log_file.flush()
        self.stdout_original.flush()
    
    def close(self):
        """Fecha o arquivo de log e restaura o stdout original."""
        if self.fechado:
            return  # Já foi fechado, não faz nada
        
        self._registrar_fim()
        self.log_file.close()
        sys.stdout = self.stdout_original
        self.fechado = True
    
    def __enter__(self):
        """Permite uso com context manager (with statement)."""
        sys.stdout = self
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Fecha o logger quando sair do context manager."""
        self.close()


# Função auxiliar para inicializar o logger
def iniciar_logger(log_dir='logs'):
    """
    Inicializa o sistema de logging e retorna o objeto Logger.
    
    Args:
        log_dir: Diretório onde os logs serão salvos
        
    Returns:
        Objeto Logger configurado
    """
    logger = Logger(log_dir)
    sys.stdout = logger
    return logger

