from langchain_community.document_loaders import PyPDFLoader
from langchain_openai import ChatOpenAI
from langchain_text_splitters import RecursiveCharacterTextSplitter

# 1. Cargar el Documento PDF
loader = PyPDFLoader("C:\\Users\\feder\\Desktop\\IA CURSO\\curso_ia\\Tema 3\\quijote.pdf")
pages = loader.load()

# Dividimos el texto en Chunks: fragmentos mas pequeños:
text_explitter = RecursiveCharacterTextSplitter(
    chunk_size=3000,   # Tokens = aprox 2500 palabras.
    chunk_overlap=200  # Caracteres.
)

chunks = text_explitter.split_documents(pages)

# 3. Combinar todas las paginas en un texto unico.
# full_text=""
# for page in pages:
#    full_text += page.content + "\n"

# 4. Pasamos el texto por el LLM:
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)
summaries=[] # Lista vacia.
for chunk in chunks:
    response = llm.invoke(f"Haz un resumen de los puntos mas importantes del siguiente texto: {chunk.page_content}")
    summaries.append(response.content) # Concatenamos dentro de la lista.

# Creamos resumen final:
final_summary=llm.invoke(f"Combina y sintetiza estos resumenes en un resumen coherente y completo: {" ".join(summaries)}")
print(final_summary.content)


