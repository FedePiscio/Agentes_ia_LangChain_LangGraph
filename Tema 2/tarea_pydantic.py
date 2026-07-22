from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langchain.output_parsers import PydanticOutputParser
from langchain.prompts import PromptTemplate
import os

# PASO 1 ---- DEFINIR EL MODELO PYDANTIC ----

class AnalisisTexto(BaseModel):
    resumen: str = Field(description="Resumen breve del texto.") 
    sentimiento: str = Field(description="Sentimiento del texto (Positivo, Neutro o Negativo)") 
    palabras_clave: list[str] = Field(description="Lista de palabras clave del texto")

# PASO 2 ---- CREAR EL PARSER ----

# Crear el parser con nuestro modelo
parser = PydanticOutputParser(pydantic_object=AnalisisTexto)

# Ver las instrucciones que genera automaticamente
print("Instrucciones Generadas:")
print(parser.get_format_instructions())

# PASO 3 ---- CREAR EL PROMPT TEMPLATE ----

prompt = PromptTemplate(
    template= """Eres un experto de texto. Analiza el siguiente texto con mucho cuidado y 
    proporciona un analisis detallado.
    
    {format_instructions}

    Texto a analizar:
    {texto}
    
    Analisis:""",
        input_variables=["texto"],
        partial_variables={"format_instructions": parser.get_format_instructions()}
)

# PASO 4 ---- CONFIGURAR EL LLM ----

llm = ChatOpenAI(
    model="gpt-4o-mini", 
    temperature=0.3 # Baja temperatura para respuestas mas consistentes.
)

# PASO 5 ---- CREAR CADENA DE PROCEDIMIENTO ----

# Crear la cadena: prompt - llm - parser
chain = prompt | llm | parser

# PASO 6 ---- EJECUTAR EL ANALISIS ----

if __name__ == "__main__":

    texto_prueba = """La nueva pelicula de ciencia ficcion Estrella Galactica es absolutamente
    espectacular. Los efectos visuales son impresionantes y la trama mantiene la tension durante
    toda la pelicula. Los actores principales entregan actuaciones convincentes que realmente te
    hacen creer en este mundo futurista.
    Sin duda una de las mejores peliculas del año."""


    try:
        # Invocar la cadena
        resultado = chain.invoke({"texto": texto_prueba})
        # Acceder a los datos
        print("=== RESULTADO DEL ANALISIS ===")
        print(f"Resumen: {resultado.resumen}")
        print(f"Sentimiento: {resultado.sentimiento}")
        print(f"Palabras claves: {",".join(resultado.palabras_clave)}")
        # Exportar como JSON
        print("\n=== JSON RESULTANTE ===")
        print(resultado.model_dump_json(indent=2))
        # Exportar como diccionario
        dict_resultado = resultado.model_dump()
        print(f"\nTipo de objeto: {type(resultado)}")
        print(f"Tipo de diccionario: {type(dict_resultado)}")

    except Exception as e:
        print(f"X Error durante el procesamiento: {e}")