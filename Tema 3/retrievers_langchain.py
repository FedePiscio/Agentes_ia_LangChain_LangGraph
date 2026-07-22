from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings                            # Vectorizar

# Primero: Consultamos la base de datos vectorial con Chroma:
vectorstore = Chroma(
    embedding_function=OpenAIEmbeddings(model="text-embedding-3-large"),                  # Le indicamos el modelo a utilizar.
    persist_directory="C:\\Users\\feder\\Desktop\\IA CURSO\\curso_ia\\Tema 3\\chroma_db"  # Ruta donde se almacenara la base de datos.
)

# Segundo: Instanciamos un Objeto: Retriever a partir de una base de datos:
# Convertimos la base de dato a objeto: Retriever:
# Le indicamos las caracteristicas que queremos que tengan las busquedas que se realicen con el:
retriever= vectorstore.as_retriever(
    search_type="similarity",  # Busqueda por similitud.
    search_kwargs={"k":2}      # Argumentos: k: documentos que nos devuelve.
)


# Tercero: Definimos una consulta a la base de datos vectorial:
consulta = "¿Donde se encuentra el local del contrato en el que participa María Jiménez Campos?"

# Cuarto: 
resultado = retriever.invoke(consulta)

# Quinto: Mostramos y recorremos los resultados por similitud:
print("Top 3 documentos mas similares:\n")
for i, doc in enumerate(resultado, start=1):
    print(f"Contenido: {doc.page_content}")
    print(f"Metadatos: {doc.metadata}")