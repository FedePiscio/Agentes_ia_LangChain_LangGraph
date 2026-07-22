from langchain_core.runnables import RunnableLambda, RunnableParallel
from langchain_openai import ChatOpenAI
import json

# Configuracion del modelo
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# Procesador: limpiar espacios y limita a 500 caracteres
def preprocess_text(text):
    """Limpia el texto eliminando espacioes extras y limitando longitud"""
    return text.strip()[:500]

preprocessor = RunnableLambda(preprocess_text)

# Generacion de Resumen
def generate_summary(text):
    """Genera un resumen conciso del texto"""
    prompt = f"Reume en una sola oracion: {text}"
    response = llm.invoke(prompt)
    return response.content

summary_branch = RunnableLambda(generate_summary)

# Analisis de sentimiento con fromato JSON:
def analyze_sentiment(text):
    """Analiza el sentimiento y devuelve resultado estructurado"""
    prompt = f"""Analiza el sentimiento del siguiente texto.
    Responde UNICAMENTE en formato JSON valido:
    {{"sentimiento": "positivo|negativo|neutro", "razon": "justificacion breve"}}

    Texto: {text}"""

    response = llm.invoke(prompt)

    try:
        return json.loads(response.content)
    except json.JSONDecodeError:
        return {"sentimiento": "neutro", "razon":"Error en analisis"}

sentiment_branch = RunnableLambda(analyze_sentiment)

def merge_results(data):
    """Combina los resultados de ambas ramas en un formato unificado"""
    return {
        "resumen": data["resumen"],
        "sentimiento": data["sentimiento_data"]["sentimiento"],
        "razon": data["sentimiento_data"]["razon"]
    }

merge = RunnableLambda(merge_results)

# Ejecucion en paralelo:
parallele_analysis = RunnableParallel({
    "resumen": summary_branch,               # es el runnable 1 que se ejecutara
    "sentimiento_data": sentiment_branch     # es el runnable 2 que se ejecutara
})

# La cadena completa
chain = preprocessor | parallele_analysis | merge

review = "Este producto es muy malo. No me ha gustado nada."

#resultado = chain.invoke(review)
#print(resultado)

review_batch = [
    "Excelente producto, muy satisfecho con la compra",
    "Terrible calidad, no lo recomiendo para nada",
    "Esta bien, cumple su funcion basica pero nada especial"
]

resultado_batch = chain.batch(review_batch)
print(resultado_batch)

