# 📁 Organizador Automático de Downloads

Este é um script em Python que automatiza a organização da pasta de `Downloads`, movendo arquivos soltos (vídeos, imagens, documentos e instaladores) para suas respectivas pastas estruturadas.

## 🚀 Como Funciona
O script varre a pasta de Downloads, identifica a extensão do arquivo e o move automaticamente:
- **Imagens:** `.jpg`, `.png`, `.gif`, etc.
- **Vídeos:** `.mp4`, `.mkv`, `.avi`, etc.
- **Documentos:** `.pdf`, `.docx`, `.xlsx`, `.txt`, etc.
- **Instaladores:** `.exe`, `.msi`.

Se a pasta de destino não existir, o próprio script se encarrega de criá-la.

## 🛠️ Tecnologias Utilizadas
- **Python 3**
- Bibliotecas nativas: `os` e `shutil` (não requer instalações externas)

## 📦 Como Executar
1. Certifique-se de ter o Python instalado.
2. Clone o repositório ou baixe o arquivo `organizador.py`.
3. Execute o script no terminal:
   
   python organizador.py