import shutil
import os
from datetime import datetime

def realizar_backup():
    # Pasta que será feito o backup (nosso banco simulado)
    pasta_origem = 'dados_banco'
    
    # Nome do arquivo de backup com a data e hora atual
    data_atual = datetime.now().strftime('%Y%m%d_%H%M%S')
    nome_backup = f"backup_routevision_{data_atual}"
    
    print("--- Sistema de Backup RouteVisionAI ---")
    print(f"Iniciando compressão da pasta '{pasta_origem}'...")
    
    try:
        # Cria o arquivo .zip
        shutil.make_archive(nome_backup, 'zip', pasta_origem)
        print(f"[SUCESSO] Backup concluído! Arquivo gerado: {nome_backup}.zip")
    except Exception as e:
        print(f"[ERRO] Falha ao realizar backup: {e}")

if __name__ == "__main__":
    realizar_backup()