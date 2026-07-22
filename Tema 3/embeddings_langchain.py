from langchain_openai import OpenAIEmbeddings
import numpy as np

# Creamos el objeto OpenAIEmbeddings
embeddings = OpenAIEmbeddings(model="text-embedding-3-large")

# Creamos frases a vectorizar: Contenido semantico similar.
texto1 = "La capital de Francia es Paris."
texto2 = "Paris es un nombre habitual para mascotas."

# Creamos los vectores:
vec1 = embeddings.embed_query(texto1)
vec2 = embeddings.embed_query(texto2)

print(vec1)

# Dimensiones de los vectores:
# print(f"Dimension de los vectores: {len(vec1)}")

# Calculamos similitud con el Coseno: calcula el angulo entre los 2 vec.
# cos_sim = np.dot(vec1, vec2) / (np.linalg.norm(vec1)*np.linalg.norm(vec2))
# print(f"Similitud coseno entre vec1 y vec2: {cos_sim:.3f}") # :.3f max 3 decimales.


