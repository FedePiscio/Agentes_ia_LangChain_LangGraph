from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

chat_prompt = ChatPromptTemplate.from_messages([
    # 1ero vamos a indicar un mensaje de sistema:
    ("system","Eres un experto en analisis de sentimiento. Clasifica cada texto como: POSITIVO, NEGATIVO o NEUTRO."),
    # 2do le pasamos el historial de mensajes: Listado de pensajes:
    MessagesPlaceholder(variable_name="ejemplos"),
    # 3ro le pasamos la prgunta del usuario:
    ("human","Texto a analizar: {texto_usuario}")
])

# Few-shot examples para analisis de sentimientos
ejemplos_sentimientos = [
    HumanMessage(content="Texto a analizar: Me encanta este producto, es inscrible"),
    AIMessage(content="POSITIVO"),
    HumanMessage(content="Texto a anlizar: El servicio fue terrible, muy decepcionante"),
    AIMessage(content="NEGATIVO"),
    HumanMessage(content="Texto a anlizar: El clima esta nublado hoy"),
    AIMessage(content="NEUTRO")
]

# Generaro el prompt con los ejemplos
mensajes = chat_prompt.format_messages(
    ejemplos=ejemplos_sentimientos,
    texto_usuario="¡Que día tan maravilloso!"
)

# Ver el resultado
for i, m in enumerate(mensajes):
    print(f"Mensaje {i+1} ({m.__class__.__name__}):")
    print(m.content)
    print("-" * 40)
