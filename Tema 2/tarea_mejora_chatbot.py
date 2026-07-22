import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.schema import AIMessage, HumanMessage, SystemMessage
from langchain.prompts import PromptTemplate
# Añadimos las importaciones necesarias
from langchain.prompts import ChatPromptTemplate

# ... Configuracion de Stramlit ...
st.set_page_config(page_title="ChatBot Basico", page_icon="🤖")
st.title("🤖 Chatbot Basico con LangChain")
st.markdown("Este es un *chatbot de ejemplo* construido con Lganchain + Streamilt. !Escribe tu mensaje abajo para comenzar!")

with st.sidebar:
    st.header("Configuracion")
    temperature = st.slider("Temperatura", 0.0, 1.0, 0.5, 0.1)
    model_name = st.selectbox("Modelo",["gpt-3.5-turbo", "gpt-4", "gpt-4o-mini"])

    # Nuevo! Personalidad configurable
    personalidad = st.selectbox(
        "Personalidad del Asistente",
        [
            "Util y amigable",
            "Profesional y formal",
            "Casual y relajado",
            "Experto tecnico",
            "Creativo y divertido"
        ]
    )

    # Crear modelo
    chat_model = ChatOpenAI(model=model_name, temperature=temperature)

    # Template dinamico basado en personalidad
    system_messages = {
        "Util y amigable": "Eres un asistente util y amigable llamado ChatBot Pro. Responde de manera clara y concisa.",
        "Profesional y Formal": "Eres un asistente profesional y formal. Proporciona respuestas precisas y bien estructuradas.",
        "Casual y relajado": "Eres un asistente casual y relajado. Habla de forma natural y amigable, como un buen amigo.",
        "Experto tecnico": "Eres un asistente experto tecnico. Proporcional respuestas detalladas con precision tecnica.",
        "Creativo y divertido": "Eres un asistente creativo y divertido. Usa analogias, ejemplos creativos y manten un tono alegre."
    } 

    chat_prompt = ChatPromptTemplate.from_messages([
        ("system", system_messages[personalidad]),
        ("human", "Historial de conversacio:\n{historial}\n\nPregunta actual:{mensaje}"),
    ])

    # Actualizamos la cadena (sigue siendo simple!)
    cadena = chat_prompt | chat_model

# Inicializar el historial de mensajes en session_state
if "mensajes" not in st.session_state:
    st.session_state.mensajes = []

# Renderizar historial existente
for msg in st.session_state.mensajes:
    if isinstance(msg, SystemMessage):
        continue # no mostrar mensaje del sistema al usuario

    role = "assistant" if isinstance(msg, AIMessage) else "user"
    with st.chat_message(role):
        st.markdown(msg.content)
    
if st.button("Nueva conversacion"):
    st.session_state.mensajes = []
    st.rerun()

# Input de usuario
pregunta = st.chat_input("Escribe tu mensaje")

if pregunta:
    # Mostrar y almacenar mensaje de usuario
    with st.chat_message("user"):
        st.markdown(pregunta)
    
    # Preparar historial como texto
    historial_texto = ""
    for msg in st.session_state.mensajes[-10:]: # Ultimos 10 mensajes
        if isinstance(msg, HumanMessage):
            historial_texto += f"Usuario: {msg.content}\n"
        elif isinstance(msg, AIMessage):
            historial_texto += f"Asistente: {msg.content}\n"
    
    if not historial_texto:
        historial_texto = "No hay historial previo"
    
    # Generar y mostrar respuesta del asistente:
    try:
        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            full_response = ""

            # Streaming de la respuesta con ChatPromptTemplate
            for chunk in cadena.stream({"mensaje": pregunta, "historial": historial_texto}):
                full_response += chunk.content
                response_placeholder.markdown(full_response + "|")
            
            response_placeholder.markdown(full_response)
        
        # Almacenar mensaje en el historial
        st.session_state.mensajes.append(HumanMessage(content=full_response))
        st.session_state.mensajes.append(AIMessage(content=full_response))
    
    except Exception as e:
        st.error(f"Error al generar respuesta: {str(e)}")
        st.info("Verificar que tu API Key de OpenAI este configurada correctamente.")