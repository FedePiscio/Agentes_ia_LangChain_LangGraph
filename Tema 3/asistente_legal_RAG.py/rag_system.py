from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI # --> Permite transformar la consulta y para peticiones a llm
# from langchain.prompts import PromptTemplate --> Reemplazada 
from langchain_core.prompts import PromptTemplate # --> Construir plantilla donde incorporaremos el contexto
from langchain_core.runnables import RunnablePassthrough 
from langchain_core.output_parsers import StrOutputParser # --> Transforma resultado en cadena de texto.
# from langchain.retrievers.multi_query import MultiQueryRetriever --> Reemplazada
from langchain_classic.retrievers.multi_query import MultiQueryRetriever # --> Consultas
from langchain_classic.retrievers import EnsembleRetriever
import streamlit as st # --> Interfaz Grafica.
from config import *
from prompts import *


# Funcion inicializadora del sistema:
@st.cache_resource
def initialize_rag_system():
    
    # Vector Store:
    vectoresstore = Chroma(
        embedding_function=OpenAIEmbeddings(model=EMBEDDING_MODEL),
        persist_directory=CHROMA_DB_PATH
    )

    # Modelos
    llm_queries = ChatOpenAI(model=QUERY_MODEL, temperature=0)
    llm_generation = ChatOpenAI(model=GENERATION_MODEL, temperature=0)

    # Retriever MMR (Maximal Margin Relevance)
    base_retriever = vectoresstore.as_retriever(
        search_type=SEARCH_TYPE,
        sarch_kwargs={
            "k": SEARCH_K,
            "lambda_mult": MMR_DIVERSITY_LAMBDA,
            "fetch_k": MMR_FETCH_K
        }
    )

    # Retriever adicional con COSENO similarity para comparar
    similarity_retriever = vectoresstore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": SEARCH_K}
    )

    # Prompt personalzado para el MultiQueryRetriever:
    multi_query_prompt = PromptTemplate.from_template(MULTI_QUERY_PROMPT)

    # MultiQueryRetriever con prompt personalizado:
    mml_multi_retriever = MultiQueryRetriever.from_llm(
        retriever=base_retriever,
        llm=llm_queries,
        prompt=multi_query_prompt
    )

    # Ensemble Retriever que combina MMR + Conseno Similarity:
    # Si esta activo:
    if ENABLE_HYBRID_SEARCH:
        ensemble_retriever = EnsembleRetriever(
            # Definimos varios retrievers:
            retrievers=[mml_multi_retriever, similarity_retriever],
            # Asignamos diferentes pesos a cada uno de los sistemas:
            weights=[0.7,0.3], # Mayor peso a mmr
            similarity_threshold=SIMILARITY_THRESHOLD
        )
        final_retriever= ensemble_retriever
    else:
        final_retriever=mml_multi_retriever

    # Prompt Final:
    prompt = PromptTemplate.from_template(RAG_TEMPLATE)

    # Funcion para formatear y preprocesar los documentos recuperados 
    # Permite al llm proporcionarnos mejores reulstados.
    def format_docs(docs):
        formatted=[]
        # Para cada uno de los docuimentos 
        for i, doc in enumerate(docs, 1):
            header = f"[Fragmento {i}]"
            # Si el fragmento tiene metadatos:
            if doc.metadata:
                if 'source' in doc.metadata:
                    # Esto nos permite agregar la fuente al fragmento: permite mejorar la relacion de los fragmentos:
                    # Si encontramos los caracteres dividimos y nos quedamos con el ultimo elemento: nombre del documento.
                    # Si no encotnramos los caracteres nos quedamos con el nombre del documento y lo almacenamos en source
                    # De lo contrario nos quedamos con el nombre del documento y lo almacenamos en source
                    source= doc.metadata["source"].split("\\")[-1] if "\\" in doc.metadata["source"] else doc.metadata["source"]
                    # Concatenamos a la cabecera el source:
                    header += f" - Fuente: {source}"
                # Tambien podemos añadir el numero de pagina dentro del documento original:
                if 'page' in doc.metadata:
                    header += f" - Pagina: {doc.metadata['page']}"
            # Por ultimo concatenamos la informacion del fragmento el propio contenido del fragmento:
            content = doc.page_content.strip() # strip(): elimina saltos de linea, espacios, etc.
            formatted.append(f"{header}\n{content}")

        # Devolvemos el conjunto de fragmentos:
        return "\n\n".join(formatted) # Toma los elementos de la lista y los concatena con \n\n
 
    rag_chain=(
        {
            "context": final_retriever | format_docs, #--> Contexto se corresponde a lo que devuelva el mml.
            "question": RunnablePassthrough() #--> Es un metodo para pasar la pregunta posteriormente por que no la sabemos ahora.
        } 
        | prompt  #--> Los argumentos previos se pasan al primer elemento de la cadena.
        | llm_generation 
        | StrOutputParser()
    )

    # Devolvemos el mml_multi_retriever por si lo necesitamos en posteriores clases:
    return rag_chain, mml_multi_retriever

# Funcion invocacion:
def query_rag(question):
    try:
        rag_chain, retriever = initialize_rag_system()
        # Obtenemos respuesta:
        response = rag_chain.invoke(question)
        # Obtener documentos para mostrarlos
        docs = retriever.invoke(question) # --> Funcion que se dejara de usar: deberia ser --> retriever.invoke(question)
        # Formatear los documnetos para mostrar:
        docs_info =[]
        for i, doc in enumerate(docs[:SEARCH_K], 1):
            doc_info = {
                "fragmento": i,
                "contenido": doc.page_content[:1000] + "..." if len(doc.page_content) > 1000 else doc.page_content, # Mostramos solo 1000 caracteres del contenido.
                "fuente": doc.metadata.get('source', 'No especificada').split("\\")[-1], # Si no hay source devuelve, No Especificada.
                "pagina": doc.metadata.get('page', 'No especificada')
            }
            # Concatenamos la Informacion para cada uno de los documentos:
            docs_info.append(doc_info)
        # Devuelve:
        return response, docs_info
    
    except Exception as e:
        error_msg: f"Error al procesar la consulta: {str(e)}"
        return error_msg, []
    
def get_retriever_info():
    """Obtiene informacion sobre la configuracion del retiever"""
    return {
"tipo": f"{SEARCH_TYPE.upper()} + MultiQuery" + ("+ Hybrid" if ENABLE_HYBRID_SEARCH else ""),
        "documentos": SEARCH_K,
        "diversidad": MMR_DIVERSITY_LAMBDA,
        "candidatos": MMR_FETCH_K,
        "umbral": SIMILARITY_THRESHOLD if ENABLE_HYBRID_SEARCH else "N/A"
    }

