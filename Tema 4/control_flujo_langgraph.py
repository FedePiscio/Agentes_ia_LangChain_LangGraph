from typing import TypedDict
from langgraph.graph import StateGraph, START, END


# Definir el Estado General:
class State(TypedDict):
    numero: int
    resultado: str

# Inicializacion del Grafo:
graph = StateGraph(State)

# Definir los nodos del workflow:
def caso_par(state):
    return {"resultado": "El numero es par"}

def caso_impar(state):
    return {"resultado": "El numero es impar"}

# Agregamos los Nodos al Grafo:
graph.add_node("Par", caso_par)
graph.add_node("Impar", caso_impar)

# Definimos la funcion de routing para decidir la rama de ejecucion.
def definir_rama(state): # recibe el estado general.
    if state['numero'] % 2 == 0:
        return "Par"
    else:
        return "Impar"

# Añadir el edge condicional al workflow:
graph.add_conditional_edges(START, definir_rama)

# Conectar ambos casos al final: 
# Le indicamos que cualquiera de ambos es el Final del proces.
graph.add_edge("Par", END)
graph.add_edge("Impar", END)

# Compilamos el grafo:
compiled = graph.compile()

# Probar el grafo con ejemplos:
print(compiled.invoke({"numero": 4})["resultado"])
print(compiled.invoke({"numero": 5})["resultado"])
