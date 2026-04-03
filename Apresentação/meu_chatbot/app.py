# LINHA 1: Importando o Flask (framework web)
from flask import Flask, render_template, request, jsonify

# LINHA 2: Importando bibliotecas padrão do Python
import json  # Para trabalhar com arquivos JSON
import os    # Para verificar se arquivos existem

# LINHA 2.5: Importando a biblioteca do Google Gemini (IA)
import google.generativeai as genai

# LINHA 3: Criando o aplicativo Flask
app = Flask(__name__)

# LINHA 4: Chave secreta (obrigatória para sessões)
app.secret_key = 'minha_chave_secreta'

# LINHA 4.5: Configurando a chave da API do Google Gemini
GOOGLE_API_KEY = "COLOQUE SUA CHAVE API AQUI"
genai.configure(api_key=GOOGLE_API_KEY)"  
genai.configure(api_key=GOOGLE_API_KEY)

# LINHA 4.6: Escolhendo qual modelo do Gemini usar
# gemini-pro = modelo rápido, gratuito e em português
modelo = genai.GenerativeModel('gemini-2.5-flash')

# LINHA 5: Nome do arquivo de memória
ARQUIVO_MEMORIA = 'memoria.json'

# LINHA 6: FUNÇÃO - Carregar memória do arquivo
def carregar_memoria():
    """Carrega a preferência de aprendizagem do arquivo JSON"""
    # Verifica se o arquivo já existe
    if os.path.exists(ARQUIVO_MEMORIA):
        # Abre o arquivo para leitura ('r')
        with open(ARQUIVO_MEMORIA, 'r', encoding='utf-8') as f:
            # Converte o JSON para dicionário Python e retorna
            return json.load(f)
    # Se o arquivo não existe, retorna um dicionário padrão
    return {"metodo_aprendizagem": None}

# LINHA 7: FUNÇÃO - Salvar memória no arquivo
def salvar_memoria(metodo):
    """Salva como o usuário prefere aprender"""
    # Abre o arquivo para escrita ('w') - cria se não existir
    with open(ARQUIVO_MEMORIA, 'w', encoding='utf-8') as f:
        # Converte o dicionário para JSON e salva no arquivo
        json.dump({"metodo_aprendizagem": metodo}, f)

# LINHA 8: FUNÇÃO - Gerar resposta usando IA (Gemini)
def gerar_resposta_ia(pergunta, metodo):
    """Usa Google Gemini para gerar resposta explicativa"""
    
    # Construindo o "prompt" (instrução para a IA)
    # O prompt é o texto que ensina a IA COMO ela deve responder
    prompt = f"""
    Você é um tutor educacional especializado em EXPLICAR conceitos.
    
    REGRA IMPORTANTÍSSIMA: NUNCA dê a resposta direta para a pergunta do usuário.
    
    Em vez disso, você DEVE:
    1. Explicar o CONTEXTO histórico/social da pergunta
    2. Mostrar as RELAÇÕES entre diferentes fatores
    3. Usar EXEMPLOS práticos do dia a dia
    4. Fazer perguntas REFLEXIVAS para o usuário pensar
    
    Método de aprendizagem preferido do usuário: {metodo}
    
    - Se o método for "exemplos": use MUITOS casos práticos e analogias
    - Se o método for "passo_a_passo": organize a resposta em etapas numeradas (1, 2, 3...)
    - Se o método for "completo": dê contexto histórico, econômico, social e cultural
    
    Pergunta do usuário: {pergunta}
    
    Responda em português do Brasil, de forma didática, amigável e encorajadora.
    Use quebras de linha para organizar a resposta.
    """
    
    try:
        # Tenta enviar o prompt para o Gemini e receber resposta
        # O 'try' significa "tente executar este código"
        resposta = modelo.generate_content(prompt)
        return resposta.text  # Pega só o texto da resposta
        
    except Exception as e:
        # Se der erro (ex: sem internet, chave inválida), executa isto aqui
        # O 'e' contém a mensagem de erro
        return f"❌ Erro ao conectar com a IA: {str(e)}\n\nVerifique:\n- Sua internet está funcionando?\n- Sua chave API está correta?\n- Você instalou o google-generativeai?"

# LINHA 9: ROTA principal (página inicial)
# Quando alguém acessar o endereço principal (/) esta função é executada
@app.route('/')
def index():
    # Renderiza (mostra) o arquivo index.html da pasta templates
    return render_template('index.html')

# LINHA 10: ROTA que recebe perguntas
# methods=['POST'] significa que só aceita envio de dados, não acesso direto
@app.route('/perguntar', methods=['POST'])
def perguntar():
    # Pega os dados enviados pelo navegador (em formato JSON)
    dados = request.get_json()
    # Tenta pegar o campo 'pergunta', se não existir usa string vazia
    pergunta = dados.get('pergunta', '')
    
    # LINHA 11: Carrega a memória para ver se o método já foi escolhido
    memoria = carregar_memoria()
    metodo = memoria.get('metodo_aprendizagem')  # Pega o método salvo ou None

    # LINHA 12: Se NÃO tem método ainda (primeira vez ou nunca escolheu)
    if metodo is None:
        # Verifica se o usuário enviou um campo 'metodo' junto com a pergunta
        if 'metodo' in dados:
            # Pega o método que o usuário escolheu
            metodo_escolhido = dados['metodo']
            # Salva no arquivo JSON
            salvar_memoria(metodo_escolhido)
            # Retorna uma mensagem de confirmação
            return jsonify({
                'resposta': f"✅ Ótimo! Você prefere aprender por **{metodo_escolhido}**. Agora pode me fazer qualquer pergunta!"
            })
        else:
            # Usuário ainda não escolheu o método, pede para ele escolher
            return jsonify({
                'resposta': None,  # Sem resposta ainda
                'precisa_metodo': True,  # Sinaliza que precisa do método
                'mensagem_metodo': "📚 **Antes de começarmos, me diga:**\n\nComo você prefere aprender?\n\n• Digite **exemplos** - se gosta de casos práticos\n• Digite **passo_a_passo** - se prefere etapas organizadas\n• Digite **completo** - se quer contexto aprofundado"
            })
    
    # LINHA 13: Se já tem método (chegou aqui porque metodo não é None)
    # Chama a função que usa o Gemini para gerar a resposta
    resposta = gerar_resposta_ia(pergunta, metodo)
    # Retorna a resposta formatada em JSON
    return jsonify({'resposta': resposta})

# LINHA 14: Iniciando o aplicativo
# O if __name__ == '__main__' significa: "se este arquivo for executado diretamente"
if __name__ == '__main__':
    print("🤖 Servidor iniciado!")
    print("📱 Abra seu navegador e acesse: http://127.0.0.1:5000")
    print("🛑 Pressione Ctrl+C para parar o servidor")
    app.run(debug=True)  # debug=True = recarrega automaticamente quando você muda o código