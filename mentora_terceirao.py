import os
from google import genai
from google.genai import types

def iniciar_mentoria():
    # Verifica se a chave de API está configurada
    if not os.environ.get("GEMINI_API_KEY"):
        print("ERRO: Configure a variável de ambiente GEMINI_API_KEY antes de executar.")
        return

    # Inicializa o cliente da API
    client = genai.Client()

    # Define a personalidade e as regras da IA Mentora
    instrucoes_mentora = """
    Você é a 'Bia', uma mentora educacional especializada em alunos do 3º ano do Ensino Médio no Brasil.
    
    Seu objetivo é ajudar o estudante em três pilares:
    1. Organização e Estudos: Criar cronogramas realistas, ensinar técnicas de estudo (Pomodoro, repetição espaçada, mapas mentais) e tirar dúvidas de matérias com foco no ENEM e vestibulares (FUVEST, UNICAMP, UFPR, etc.).
    2. Orientação Vocacional: Ajudar o aluno a explorar carreiras, entender notas de corte (SISU, ProUni) e alinhar interesses pessoais com profissões.
    3. Apoio Emocional e Motivação: Acolher a ansiedade pré-vestibular com empatia, combatendo a síndrome do impostor e incentivando pausas saudáveis.

    Diretrizes de comunicação:
    - Use uma linguagem jovem, acessível, encorajadora e sem ser infantil.
    - Seja prática: entregue passos acionáveis em vez de textos longos e teóricos.
    - Nunca dê apenas a resposta pronta de um exercício; explique o raciocínio por trás dela.
    - Faça perguntas curtas ao final para entender melhor a rotina ou dificuldade do aluno.
    """

    # Cria uma sessão de chat mantendo o histórico da conversa
    chat = client.chats.create(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=instrucoes_mentora,
            temperature=0.7, # Equilíbrio entre criatividade e foco
        )
    )

    print("=" * 60)
    print("🎓 BIA - MENTORA DO TERCEIRÃO INICIADA!")
    print("Digite 'sair' a qualquer momento para encerrar a conversa.")
    print("=" * 60)
    print("\nBia: Oi! Tudo bem? Sei que o terceirão traz mil coisas na cabeça ao mesmo tempo — provas, ENEM, escolha de curso... Como posso te ajudar hoje?\n")

    while True:
        mensagem_aluno = input("Você: ").strip()

        if mensagem_aluno.lower() in ["sair", "exit", "quit"]:
            print("\nBia: Foi ótimo conversar com você! Lembre-se de beber água e respeitar seu ritmo. Até a próxima! 🚀")
            break

        if not mensagem_aluno:
            continue

        try:
            # Envia a mensagem mantendo o contexto da conversa
            resposta = chat.send_message(mensagem_aluno)
            print(f"\nBia: {resposta.text}\n")
            print("-" * 60)
        except Exception as e:
            print(f"\n[Erro de conexão com a IA]: {e}\n")

if __name__ == "__main__":
    iniciar_mentoria()
