from ollama import chat

def ask(que):
    response = chat(
        model='llama3.2',
        messages=[
            {'role': 'user', 'content': que}
        ]
    )
    return response.message.content