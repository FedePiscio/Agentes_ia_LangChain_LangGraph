from langgraph.graph import MessagesState, StateGraph, START
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
import sqlite3
from langgraph.checkpoint.sqlite import SqliteSaver

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
workflow = StateGraph(state_schema=MessagesState)

def chatbot_node(state):
    """Nodo que procesa mensjaes y procesa respuestas"""
    system_prompt = "Eres un asistente amigable que recuerda conversaciones previas."
    # Obtener todos los mensajes que tenemos que enviar a nuestro llm.
    mesages = [SystemMessage(content=system_prompt)] + state["messages"]
    response = llm.invoke(mesages)
    return {"messages":[response]}

# A nuestro grafo le añadimos el nodo:
workflow.add_node("chatbot", chatbot_node)
# Añadimos la unica arista o eje de ejecucion:
workflow.add_edge(START, "chatbot")
# Compilar el grafo

# Definimos una conexion:
conn = sqlite3.connect("historial.db", check_same_thread=False)

# Creamos la memoria con la conexion:
memory = SqliteSaver(conn)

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
        
