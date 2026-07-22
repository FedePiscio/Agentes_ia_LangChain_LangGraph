from pydantic import BaseModel, Field

# Estructura que nos debera devolver nuestro LLM:
class AnalisisCV(BaseModel):
    # Extraer nombre del candidato:
    nombre_candidato: str = Field(description="Nombre completo del candidato extraido del cv.")
    # Extraer experiencia del candidato:
    experiencia_años: int = Field(description="Años totales de experienca laboral relevante.")
    # Extraemos lista de habilidades:
    habilidades_clave: list[str] = Field(description="Lista de las 5-7 habilidades del candidato mas relevantes para el puesto.")
    # Extraemos la Educacion del Candidato:
    educacion: str = Field(description="El nivel educativo mas alto y la especializacion principal del candidato.")
    # Extraemos la experiencia relevante:
    experiencia_relevante: str = Field(description="Resumen conciso de la experiencia mas relevante para el puesto especifico.")
    # Extraemos las fortalezas del candidato:
    fortalezas: list[str] = Field(description="3-5 principales fortalezas del candidato basadas en su perfil.")
    # Extraermos areas de mejora del candidato:
    areas_mejora: list[str] = Field(description="2-4 areas donde el candidato desarrollarse o mejorar.")
    # Extraemos el % porcentaje de ajuste al puesto: definimos valores maximos y minimos:
    porcentaje_ajuste: int = Field(description="Porcentaje de ajuste al puesto (0-100) basado en experiencia, habilidades y formacion.", ge=0, le=100)