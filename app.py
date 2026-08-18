from flask import Flask, render_template, request, send_from_directory
import os

app = Flask(__name__)

DOWNLOAD_FOLDER = os.path.join(app.root_path, 'static', 'downloads')
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)


@app.route('/')
def index():
    user_agent = request.headers.get('User-Agent', '').lower()

    # Identifica o tipo específico do dispositivo
    if 'android' in user_agent:
        dispositivo = "Android"
        tipo = "mobile"
    elif 'iphone' in user_agent or 'ipad' in user_agent:
        dispositivo = "iOS"
        tipo = "mobile"
    elif 'windows' in user_agent:
        dispositivo = "Windows"
        tipo = "desktop"
    elif 'macintosh' in user_agent:
        dispositivo = "macOS"
        tipo = "desktop"
    else:
        dispositivo = "Desconhecido"
        tipo = "outros"

    return render_template('index.html', dispositivo=dispositivo, tipo=tipo)


@app.route('/download')
def download_file():
    user_agent = request.headers.get('User-Agent', '').lower()

    # Define o arquivo de acordo com o dispositivo detectado
    if 'android' in user_agent:
        nome_arquivo = "atualizacao.apk"  # Arquivo para Android
    elif 'iphone' in user_agent or 'ipad' in user_agent:
        nome_arquivo = "atualizacao.mobileconfig"  # Arquivo/Perfil para iOS
    elif 'windows' in user_agent:
        nome_arquivo = "atualizacao.exe"  # Arquivo para Windows
    else:
        nome_arquivo = "atualizacao_geral.zip"  # Arquivo para outros sistemas

    caminho_completo = os.path.join(DOWNLOAD_FOLDER, nome_arquivo)

    # Se o arquivo do dispositivo específico existir, envia ele
    if os.path.exists(caminho_completo):
        return send_from_directory(DOWNLOAD_FOLDER, nome_arquivo, as_attachment=True)

    # Caso o arquivo específico não exista na pasta, tenta um genérico
    arquivo_padrao = "atualizacao.bin"
    if os.path.exists(os.path.join(DOWNLOAD_FOLDER, arquivo_padrao)):
        return send_from_directory(DOWNLOAD_FOLDER, arquivo_padrao, as_attachment=True)

    return f"Erro: O arquivo de atualização para {nome_arquivo} não foi encontrado na pasta do servidor.", 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)