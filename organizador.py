import os
import shutil

#1. Defina o caminho da sua pasta de Downloads
# O 'os.path.expanduser("~")' já acha a pasta do seu usuário automaticamente!
PASTA_DOWNLOADS = os.path.join(os.path.expanduser("~"), "Downloads")

#2. Defina o mapeamento de quais extensões vão para quais pastas
REGRAS_ORGANIZACAO = {
    "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "PDFs_e_Documentos":[".pdf", ".docx", ".doc", ".xlsx", ".txt", ".pptx"],
    "Instaladores":[".exe", ".msi"]
}

def organizar_downloads():
    print("🚀 Iniciando a faxina na pasta Downloads... ")
    
    # Verificar se a pasta Downloads realmente existe
    if not os.path.exists(PASTA_DOWNLOADS):
        print(print(f"Caminho não encontrado: {PASTA_DOWNLOADS}"))
        return
    
    # Listar todos os arquivos que estão soltos na pasta
    for arquivo in os.listdir(PASTA_DOWNLOADS):
        caminho_completo = os.path.join(PASTA_DOWNLOADS, arquivo)
        
        # Ignorar se for uma pasta, só queremos mexer em arquivos soltos
        if os.path.isdir(caminho_completo):
            continue
        
        # Pega a extensão do arquivo (ex: .pdf, .exe) e transforma em minúsculo
        nome_arquivo, extensao = os.path.splitext(arquivo)
        extensao = extensao.lower()
        
        # Descobrir para qual pasta o arquivo deve ir
        pasta_destino_nome = None
        for pasta, extensoes_suportadas in REGRAS_ORGANIZACAO.items():
            if extensao in extensoes_suportadas:
                pasta_destino_nome = pasta
                break
            
        # Se achou uma pasta correspondente nas regras, move o arquivo
        if pasta_destino_nome:
            caminho_pasta_destino = os.path.join(PASTA_DOWNLOADS, pasta_destino_nome)
            
            # Se a pasta (ex: Instaladores) não existr ainda, o Python cria ela
            if not os.path.exists(caminho_pasta_destino):
                os.makedirs(caminho_pasta_destino)
                print(f"📂 Pasta criada: {pasta_destino_nome}")
                
            # Move o arquivo para a nova pasta
            try:
                shutil.move(caminho_completo, os.path.join(caminho_pasta_destino, arquivo))
                print(f"✅ Movido: {arquivo} -> {pasta_destino_nome}")
            except Exception as e:
                print(f"❌ Erro ao mover {arquivo}: {e}")
                
    print("✨ Faxina concluída com sucesso!")
# Executa a função
if __name__ == "__main__":
    organizar_downloads()
        