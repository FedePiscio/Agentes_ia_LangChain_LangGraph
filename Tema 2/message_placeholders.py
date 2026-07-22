from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

chat_prompt = ChatPromptTemplate.from_messages([
    # 1ero vamos a indicar un mensaje de sistema:
    ("system","Eres un asistente util que mantiene el contexto de la conversacion."),
    # 2do le pasamos el historial de mensajes: Listado de pensajes:
    MessagesPlaceholder(variable_name="historial"),
    # 3ro le pasamos la prgunta del usuario:
    ("human","{pregunta_actual}")
])

# Simulamos un historial de conversacion
historial_conversacion = [
    HumanMessage(content="Cual es la capital de Francia?"),
    AIMessage(content="La Capital de Francia es Paris."),
    HumanMessage(content="Y cuantos habitantes tiene?"),
    AIMessage(content="Paris tiene aproximadamente 2.2 millones de habitantes en la ciudad propiamente dicha")
]

mensajes = chat_prompt.format_messages(
    historial=historial_conversacion,
    pregunta_actual="¿Puedes decirme algo interesante de su arquitectura?"
)

for m in mensajes:
    print(m.content)