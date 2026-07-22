from langgraph.graph import MessagesState, StateGraph, START
from langgraph.checkpoint.memory import MemorySaver
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.messages import trim_messages

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

class WindowedState(MessagesState):
    pass

workflow = StateGraph(state_schema=WindowedState)

trimmer = trim_messages(
    strategy="last",     # Ultimos mensajes.
    max_tokens=4,        # Que tome los ultimos 4 tokens.
    token_counter=len,   # Indicamos que 1 token = mensaje completo.
    start_on="human",    # Que tome como mensaje de inicio el del humano.
    include_system=True  # Que incluya dentro de los 6 tokens el prompt del sistema definido.
)

def chatbot_node(state):
    """Nodo que procesa mensjaes y procesa respuestas"""
    trimmed_messages = trimmer.invoke(state["message"])
    system_prompt = "Eres un asistente amigable que recuerda conversaciones previas."
    # Obtener todos los mensajes que tenemos que enviar a nuestro llm.
    mesages = [SystemMessage(content=system_prompt)] + trimmed_messages
    response = llm.invoke(mesages)
    return {"messages":[response]}

# A nuestro grafo le añadimos el nodo:
workflow.add_node("chatbot", chatbot_node)
# Añadimos la unica arista o eje de ejecucion:
workflow.add_edge(START, "chatbot")
# Compilar el grafo
memory = MemorySaver()
app = workflow.compile(checkpointer=memory)

def chat(message, thread_id="sesion_terminal"):
    config = {"configurable": {"thread_id": thread_id}}
    result = app.invoke({"messages":[HumanMessage(content=message)]}, config)
    return result["messages"][-1].content

if __name__ == "__main__":
    print("Chat en terminal (escribe 'salir' para terminar)\n")
    session_id = "sesion_terminal"

    while True:
        try:
            user_input = input("Tú: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nHasta luego!")
            break

        if not user_input:
            continue
        if user_input.lower() in {"salir", "exit", "quit"}:
            print("Hasta luego!")
            break
        respuesta = chat(user_input, session_id)

        print("Asistente:", respuesta)
        

