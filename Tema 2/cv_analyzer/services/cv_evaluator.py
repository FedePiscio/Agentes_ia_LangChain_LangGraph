from langchain_openai import ChatOpenAI
from models.cv_model import AnalisisCV
from prompts.cv_prompts import crear_sistema_prompts


# Creamos funcion evaluador de CV:
def crear_evaluador_cv():
    # Definimos el modelo llm que vamos a utilizar para la consulta:
    modelo_base = ChatOpenAI(
        model= "gpt-4o-mini",
        temperature=0.2
    )

    # Definimos el modelo estructurado de salida:
    modelo_estructurado = modelo_base.with_structured_output(AnalisisCV)

    # Creamos nuestro Chat Prompt
    chat_prompt = crear_sistema_prompts()

    # Creamos una cadena de evaluacion:
    cadena_evaluacion = chat_prompt | modelo_estructurado

    # Retornamos la cadena:
    return cadena_evaluacion

# Creamos una fucnion evaluar candidato:
def evaluar_candidato(texto_cv: str, descripcion_puesto: str) -> AnalisisCV:
    # Gestionamos los errores:
    try:
        # Creamos una variable evaluadora:
        cadena_evalucion = crear_evaluador_cv()
        # Definismo el resultado invocando la cadena:
        resultado = cadena_evalucion.invoke({
            "texto_cv": texto_cv,
            "descripcion_puesto": descripcion_puesto
        })
        # Retornamos lo que streamlit deberia mostrar por pantalla:
        return resultado
    # Definimos eventualmente el error:
    except Exception as e:
        return AnalisisCV(
            nombre_candidato="Error en procesamiento.",
            experiencia_años=0,
            habilidades_clave=["Error al procesar CV"],
            educacion="No se puede determinar",
            experiencia_relevante="Error durante el analisis",
            fortalezas=["Requiere revision manual del CV"],
            areas_mejora=["Verificar formato y legibilidad del PDF"],
            porcentaje_ajuste=0
        )


