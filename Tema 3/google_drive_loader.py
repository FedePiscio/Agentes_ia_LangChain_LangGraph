from langchain_community.document_loaders import GoogleDriveLoader

credentials_path = "C:\\Users\\feder\\Desktop\\IA CURSO\\curso_ia\\Tema 3\\credenciales.json"

# Ruta para guardar el token aoauth
token_path="C:\\Users\\feder\\Desktop\\IA CURSO\\curso_ia\\Tema 3\\token.json"


loader = GoogleDriveLoader(
    folder_id="1ZOHlWLTMAoR0yzF9K1vGkyCzJiWAvX11",
    credentials_path = credentials_path,
    token_path = token_path,
    recursive=True
)

documentos = loader.load()
print(f"Metadatos: {documentos[0].metadata}")
print(f"Contenido: {documentos[0].page_content}")