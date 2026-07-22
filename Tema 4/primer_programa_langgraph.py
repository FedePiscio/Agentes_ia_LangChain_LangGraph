from typing import TypedDict # Estructura propia de Python 
from langgraph.graph import StateGraph, START, END

# 1. Definir el esquema del Estado:
class State(TypedDict):
    texto_original: str
    texto_mayus: str
    longitud: int

# 2. Crear el grafo de estado:
graph = StateGraph(State)

# 3. Definir las funciones de los nodos:
def poner_mayusculas(state: State) -> dict:
    texto = state['texto_original']
    return {"texto_mayus": texto.upper()}

def contar_caracteres(state: State) -> dict:
    texto = state['texto_mayus']
    return {"longitud": len(texto)}

# 4. Añadir los nodos al grafo:
graph.add_node('Mayus', poner_mayusculas)
graph.add_node('Contar', contar_caracteres)

# 5. Conectar los nodos en secuencia:
graph.add_edge(START, 'Mayus') # Inicia con el nodo Mayus: Poner en Mayuscula.
graph.add_edge('Mayus', 'Contar') # Luego el nodo Contar: Longitud.
graph.add_edge('Contar', END) # Le indicamos que Contar es el nodo Final.

# 6. Compilar el Grafo:
compile_graph = graph.compile()

# 7. Invocamos el grafo con un estado inicial:
estado_inicial = {"texto_original": "Hola mundo"} # Diccionario.
resultado = compile_graph.invoke(estado_inicial) # Invocamos con estado inicial.
print(resultado) # Imprimimos por pantalla.