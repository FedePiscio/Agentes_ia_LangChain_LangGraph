from langchain_openai import ChatOpenAI
from langchain.schema import AIMessage, HumanMessage, SystemMessage # Las Clases que vamos a utilizar nuevas.
import streamlit as st # st es la abreviacion con la cual vamos a utilizar el framework.
from langchain.prompts import PromptTemplate

# Configuramos la pagina de la app.
st.set_page_config(page_title="Chatbot Basico", page_icon="🤖")
# Definimos un titulo
st.title("🤖 Chatbot Basico con SM CHAUVIE") 
# Definimos una descripcion
st.markdown("Este es un chatbot de ejmplo: con langchain + streamlit")

# Barra Lateral:
with st.sidebar:
    st.header("Configuracion")
    temperature = st.slider("Temperatura", 0.0, 1.0, 0.5, 0.1) # barra de temperatura regulable
    model_name = st.selectbox("Modelo", ["gpt-3.5-turbo", "gpt-4", "gpt-4o-mini"]) # Lista de modelos a utilizar

    # Recrear el modelo con nuevos parametros:
    chat_model = ChatOpenAI(model=model_name, temperature=temperature)

# Inicializar el historial de mensajes:
if "mensajes" not in st.session_state:
    st.session_state.mensajes = []

# Crear el template de prompt con comportamiento especifico:
promt_template = PromptTemplate(
    input_variables=["mensaje", "historial"],
    template="""Eres un asistente útil y amigable llamado ChatBot Pro creado por Federico el mejor amigo de Agustin!!!.

Historial de conversacion:
{historial}

Responde de manera clara y concisa a la siguiente pregunta: {mensaje}"""
)

# Crear cadena usando LCEL (Langchain Expression Language)
cadena = promt_template | chat_model

# Mostrar mensajes previos en la interfaz:
# Recorremos la lista de mensajes:
for msg in st.session_state.mensajes:
    if isinstance(msg, SystemMessage):
        # No muestro el mensaje por pantalla:
        continue

    role = "assistant" if isinstance(msg, AIMessage) else "user"
    
    with st.chat_message(role):
        # Le pedimos que lo represente en marckdown:
        st.markdown(msg.content)

# Boton que permite eliminar la conversacion:
if st.button("Nueva Conversacion"):
    st.session_state.mensajes = []
    st.rerun()

# Cuadro de entrada de texto de usuario:
pregunta = st.chat_input("Escribe tu mensaje: ")

# Controlamos que el usuario envio texto o lo dejo vacio:
if pregunta:
    # Mostrar inmediatamente el mensaje del usuario en la interfaz:
    # Abrimos el chat: con rol de usuario:
    with st.chat_message("user"):
        st.markdown(pregunta)
    
    # Bloque try - except:
    try:
        # Gestionamos la respuesta de nuestro asistente:
        with st.chat_message("assistant"):
            response_placeholder = st.empty() # Definimos una variable a un contenedor vacio en stremlit.
                                              # manera que permite definir un componente grafico que se actualza en tiempo de ejecucion.
            full_response = ""                # Como aun no tenemos la respuesta completa es una cadena de texto vacia.

            # Creamos el efecto de que el chatbot va escribiendo la respuesta letra por letra:
            # Straming de la respuesta:
            for chunk in cadena.stream({"mensaje": pregunta, "historial": st.session_state.mensajes}):
                full_response += chunk.content # Voy concatenando en tiempo real la respuesta
                response_placeholder.markdown(full_response + "|") # Se va representando en forma grafica en tiempo real.
            
            response_placeholder.markdown(full_response) # Representamos la respuesta completa al final de la ejecucion.

        # Necesitamos almacenar la pregunta en la memoria de Stramlit:
        # Le indicamos el rol del mensaje y la inicializamos con el contenido:
        st.session_state.mensajes.append(HumanMessage(content=pregunta))

        # Almacenamos las respuesta en memoria:
        st.session_state.mensajes.append(AIMessage(content=full_response))
    
    except Exception as e:
        st.error(f"Error al generar respuesta: {str(e)}")
        st.info("Verifica que tu API Key de OpenAI este configurada correctamente.")

