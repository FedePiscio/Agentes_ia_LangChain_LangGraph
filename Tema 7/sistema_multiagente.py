# from langgraph.prebuilt import create_react_agent  ---> Deprecado
from langchain.agents import create_agent
from langgraph_supervisor import create_supervisor
# Herramientas:
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI

# Definimos modelo a utilizar:
model = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# Definimos herramientas personalizadas:
@tool
def buscar_web(query: str) -> str:
    """Buscar informacion en la Web."""
    return f"Resultado de busqueda para: {query}"

@tool
def calcular(expresion: str) -> str:
    """Realizar calculos matematicos."""
    return f"Resultado: {eval(expresion)}"

# Crear Agentes Especializados:
agente_investigacion = create_agent(
    model=model,
    tools=[buscar_web],                                          # Le indicamos su especializacion.
    system_prompt="Eres un especialista en investigacion web.",  # Prompt.
    name="investigador"                                          # El nombre correcto que el sistema te pedía
)

agente_matematico = create_agent(
    model=model,
    tools=[calcular],                                               # Le indicamos su especializacion.
    system_prompt="Eres un especialista en calculos matematicos.",  # Prompt.
    name="matematico"                                               # El nombre correcto que el sistema te pedía
)

# Crear supervisor que coordina los agentes anteriores:
supervisor_graph= create_supervisor(
    [agente_investigacion, agente_matematico], # se definen los agentes que intervienen
    model=model,                                # Definimos el modelo que va a guiar el funcionamiento del supervisor.
    prompt="Eres un supervisor que delega tareas a especialistas segun el tipo de consulta"
    )

supervisor = supervisor_graph.compile()

# Uso del sistema multi-agente
response = supervisor.invoke({
    "messages": [{
        "role": "user",
        "content": "Buscar informacion sobre pi y calcula su valor multiplicado por 2."
    }]
})

for msg in response['messages']:
    print(msg.content)

    