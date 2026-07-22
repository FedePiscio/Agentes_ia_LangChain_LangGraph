# No incorpora herramientas pre definidas dentro de langchain. Hay que crear herramienta personalizada.
import vt
# Incorpora herramientas pre definidas dentro de langchain.                            
from langchain_tavily import TavilySearch
from langchain_community.agent_toolkits import GmailToolkit
# Para configurar credenciales:
from langchain_community.tools.gmail.utils import get_gmail_credentials, build_resource_service
# Para crear herramientas personalizadas:
from langchain.tools import tool
# De la configuracion importamos el objeto config:
from config import config
# Para utilizar fechas:
from datetime import datetime

# Validar configuracion al importar:
# De esta forma se estara validando que se encuentra todo correctamente establecido:
config.validate_required_config()

# 1- TavilySerch - Herramienta pre-construida: Herramienta que sirve para buscar:
search_tool = TavilySearch(
    max_results= 3,                  # maximo de resultados
    api_key= config.TAVILY_API_KEY   # clave del entorno
)

# 2- GmailTools - Herrameinta pre-construida:
# Creamos credenciales:
creds= get_gmail_credentials(
    token_file=config.GMAIL_TOKEN_FILE,    # le pasamos el token que esta en el entorno.
    client_secrets_file=config.GMAIL_CREDENTIALS_FILE,
    scopes=["https://mail.google.com/"]    # En que ambito va a tener acceso o a que ambito va tener acceso nuestra aplicacion.
)

# Creamos herramientas:
gmail_toolkit= GmailToolkit(api_resource=build_resource_service(credentials=creds))
gmail_tools= gmail_toolkit.get_tools()

# 3. VirusTotal Tool: PERSONSALIZADA:
@tool
def virustotal_checker(indicator: str, indicator_type: str) -> str:
    """ Analiza URLs, IPs y Hashes utilizando la API de VirusTotal:

    Args:
        indicator: URL, IP o Hash a analizar.
        indicator_type: 'url', 'ip' o 'hash'
    Returns:
        Resultado del analisis de VirusTotal.
    """

    # Funcionalidad
    try:
        # Creamos un cliente con Api key y VirusTotal:
        with vt.Client(config.VIRUSTOTAL_API_KEY) as client:
            # Controlamos si corresponde a una URL:
            if indicator_type == "url":
                # Obtenemos identificador: metodo url_id()
                url_id=vt.url_id(indicator)
                # Creamos analisis de la url:
                analysis= client.get_object("f/urls/{url_id}")
            # Controlamos si corresponde a un IP:
            elif indicator_type == "ip":
                # Creamos analisis de la ip:
                analysis= client.get_object("f/ip-addresses/{indicator}")
            # Controlamos si corresponde a un Hash:
            elif indicator_type == "hash":
                # Creamos analisis de la ip:
                analysis= client.get_object("f/files/{indicator}")
            # No corresponde a ninguna de las anteriores:
            else:
                return f"Tipo no soportado: {indicator_type}"
            # Obtenemos las estadisticas del ultimo analisis:
            stats = analysis.last_analysis_stats
            # Cuantos antivirus lo concideran malicioso:
            malicious = stats.get('malicious', 0)
            # Cuantos antivirus lo concideran sospechoso:
            suspicious = stats.get('suspicious', 0)
            # Totales:
            total = sum(stats.values())

            # Si supera 5 maliciosos el nivel es malicioso:
            if malicious > 5:
                threat_level = "MALICIOSO"
            elif malicious > 0 or suspicious > 3:
                threat_level = "SOSPECHOSO"
            else:
                threat_level = "LIMPIO"
            
            return f"""ANALISIS VIRUSTOTAL:
Indicator: {indicator}
Detecciones: {malicious}/{total} maliciosas,  {suspicious}/{total} sospechosas
Clasificacion: {threat_level}
Analisis: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"""
        
    except Exception as e:
        return f"Error VirusTotal: {str(e)}"

# Lista de herramientas para importacion:
all_tools = [search_tool, virustotal_checker] + gmail_tools