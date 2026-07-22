# Configuracion de los modelos:
EMBEDDING_MODEL = "text-embedding-3-large"
QUERY_MODEL = "gpt-4o-mini" # --> Si queremos optimizar en gastos por que va a realizar varias peticiones.
GENERATION_MODEL = "gpt-4o" # --> Respuesta final mas sofisticada.

# Configuracion del vector store:
CHROMA_DB_PATH = "C:\\Users\\feder\\Desktop\\IA CURSO\\curso_ia\\Tema 3\\chroma_db"

# Configuracion del Retriever
SEARCH_TYPE = "mmr"
MMR_DIVERSITY_LAMBDA = 0.7 # --> Balance de relevancia y diversidad. Valores de 0 a 1.
MMR_FETCH_K = 20 # --> Son los documentos iniciales a evaluar antes de aplicar MMR.
SEARCH_K = 2 # --> Cantidad de resultados finales.

# Configuracion para alternativa de Retriever hibirodo:
ENABLE_HYBRID_SEARCH = True
SIMILARITY_THRESHOLD = 0.75 # Humbral de similitud minima.