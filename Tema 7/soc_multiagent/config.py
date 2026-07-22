import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # API Keys principales
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")           # Lo obvetenmos del .env
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")           # Lo obvetenmos del .env
    VIRUSTOTAL_API_KEY = os.getenv("VIRUSTOTAL_API_KEY")   # Lo obvetenmos del .env
    
    # Gmail Configuration
    GMAIL_CREDENTIALS_FILE = os.getenv("GOOGLE_APPLICATION_CREDENTIALS") # Lo obvetenmos del .env
    GMAIL_TOKEN_FILE = os.getenv("GMAIL_TOKEN")                          # Lo obvetenmos del .env
    
    # SOC Email Configuration
    SOC_EMAIL_RECIPIENT = os.getenv("SOC_EMAIL_RECIPIENT")  # Lo obvetenmos del .env
    SOC_EMAIL_SENDER = os.getenv("SOC_EMAIL_SENDER")        # Lo obvetenmos del .env
    
    # APIs opcionales para Threat Intelligence
    # ABUSEIPDB_API_KEY = os.getenv("ABUSEIPDB_API_KEY")
    # URLVOID_API_KEY = os.getenv("URLVOID_API_KEY")
    
    # Configuración del SOC
    WEBHOOK_PORT = 8000
    DASHBOARD_PORT = 8501

    # Validación de configuración crítica
    @classmethod
    def validate_required_config(cls):
        required_keys = [
            ("OPENAI_API_KEY", cls.OPENAI_API_KEY),
            ("TAVILY_API_KEY", cls.TAVILY_API_KEY),
            ("VIRUSTOTAL_API_KEY", cls.VIRUSTOTAL_API_KEY)
        ]                                                          # Definimos las claves criticas.-
       
        # Para cada una de las claves dentro de la lista nos quedamos con la clave y el valor, y si no tenemos valor, vacio.
        missing_keys = [key for key, value in required_keys if not value]

        if missing_keys:
            raise ValueError(f"Faltan las siguientes variables de entorno: {', '.join(missing_keys)}")
        
        return True
    
config = Config()
