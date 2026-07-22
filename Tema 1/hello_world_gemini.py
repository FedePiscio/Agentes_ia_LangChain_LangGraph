from langchain_google_genai import ChatGoogleGenerativeAI

# Inicializamos el LLM:
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

# Defino tarea a resolver por modelo:
pregunta = "¿En que año llego el ser humano a la luna por primera vez"
print("Pregunta > ", pregunta)

# Definimos respuesta del modelo:
respuesta = llm.invoke(pregunta)
print("Respuesta > ", respuesta.content)


