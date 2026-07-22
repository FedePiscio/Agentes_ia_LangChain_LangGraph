from langchain_community.document_loaders import WebBaseLoader

# Creamos el objeto con el que vamos a trabajar:
loader = WebBaseLoader("https://techmind.ac/")

# Obtenemos la informacion del objeto:
docs = loader.load()

# Mostramos por pantalla el contenido 
print(docs)