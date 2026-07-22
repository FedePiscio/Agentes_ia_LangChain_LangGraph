from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings                            # Vectorizar
from langchain_community.document_loaders import PyPDFDirectoryLoader    # Leer Documentos
from langchain_text_splitters import RecursiveCharacterTextSplitter      # Fraccionar texto, docs.
import os

# Primero: Instanciar nuestro loaders: PDF docs.
loader = PyPDFDirectoryLoader("C:\\Users\\feder\\Desktop\\IA CURSO\\curso_ia\\Tema 3\\contratos")

# Segundo: Cargamos los PDF a una variable para trabajar:
documentos = loader.load()

# Tercero: Control de cantidad de documentos cargados:
print(f"Se cargaron {len(documentos)} documentos desde el directorio")

# Cuarto: Dividimos el contenido de los documentos en fragmentos: Chunks:
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=5000,
    chunk_overlap=1000
)

# Quinto: Dividimos nuestros docs:
docs_split = text_splitter.split_documents(documentos)

# Sexto: Control de cantidad de fragmentos Chunks creados:
print(f"Se crearon {len(docs_split)} chunks de texto.")

# Septimo: Creamos la base de datos vectorial con Chroma:
# Creamos base de datos desde documentos
vectorstore = Chroma.from_documents(
    docs_split,                                                                           # Le pasamos los fragmentos a almacenar.
    embedding=OpenAIEmbeddings(model="text-embedding-3-large"),                           # Le indicamos el modelo a utilizar.
    persist_directory="C:\\Users\\feder\\Desktop\\IA CURSO\\curso_ia\\Tema 3\\chroma_db"  # Ruta donde se almacenara la base de datos.
)

# Octavo: Definimos una consulta a la base de datos vectorial:
consulta = "¿Donde se encuentra el local del contrato en el que participa María Jiménez Campos?"

# Noveno: Hacemos una busqueda por similitud en la base de datos vectorial:
# k= numero determinado de chunks a devolver: fragmentos:
resultado = vectorstore.similarity_search(consulta, k=2)

# Decimo: Mostramos y recorremos los resultados por similitud:
print("Top 3 documentos mas similares:\n")
for i, doc in enumerate(resultado, start=1):
    print(f"Contenido: {doc.page_content}")
    print(f"Metadatos: {doc.metadata}")