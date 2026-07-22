from langchain_openai import ChatOpenAI # hacer uso del LLM
from langgraph_supervisor import create_supervisor # para crear el supervisor
from agents import alert_analyzer, threat_analyzer, notification_agent # Agentes
from config import config
from datetime import datetime
import json

# Inicializar el modelo para el supervisor:
supervisor_model= ChatOpenAI(
    model="gpt-4o-mini", 
    api_key=config.OPENAI_API_KEY, 
    temperature=0.1
)

# Funcion encargada de construir la arquitectura multiagente:
def build_soc_workflow():

    # Crear el supervisor multiagente:
    supervisor= create_supervisor(
        agents=[alert_analyzer,threat_analyzer, notification_agent], # Agentes a coordinar
        model=supervisor_model,                                      # LLM que guia al supervisor
        prompt= """Eres el supervisor del SOC que coordina EXACTAMENTE 3 pasos secuenciales.

AGENTES DISPONIBLES:
1. **alert_analyzer**: Analiza IOCs y determina VERDADERO/FALSO POSITIVO
2. **threat_analyzer**: Evalúa severidad y propone mitigación (solo para verdaderos positivos)  
3. **notification_agent**: Envía email final con resultados

FLUJO OBLIGATORIO - NO DESVIAR:
1. PASO 1: Delegar a "alert_analyzer" para análisis inicial
2. PASO 2: Si VERDADERO POSITIVO → "threat_analyzer" | Si FALSO POSITIVO → saltar a paso 3
3. PASO 3: Delegar a "notification_agent" para envío final
4. FINALIZAR: Cuando notification_agent complete, TERMINAR inmediatamente

REGLAS CRÍTICAS:
- NO HACER análisis propio - solo coordinar agentes
- NUNCA volver a un agente ya ejecutado
- TERMINAR después del notification_agent
- NO continuar después de enviar email
- Máximo 3 delegaciones por alerta

FORMATO DE DELEGACIÓN:
- "Delegando a alert_analyzer para..."
- "Delegando a threat_analyzer para..." 
- "Delegando a notification_agent para..."
- "PROCESO COMPLETADO"

Si un agente ya fue ejecutado, NO volver a ejecutarlo.""",
        add_handoff_back_messages=True, # Significa que cuando invocamos un agente le va a proporcionar todo el historial de mensajes.
        output_mode="full_history"      # Significa que cuando nos devuelva el resultado no nos devuelva unicamente una lista reduicida.
    ) 

    return supervisor.compile() # Devolvemos el grafo de langgraph compilado.

# Instancia global del workflow del supervisor:
soc_workflow = build_soc_workflow()

# Funcion Auxiliar:
def process_security_alert(alert_data: dict, incident_id: str, processing_context: dict = None) -> dict:
    # Si no tenemos processing_context:
    if processing_context is None:
        processing_context = {}
    # Preparar mensaje inicial/usuario para el supervisor:
    initial_message=f"""ALERTA SOC PARA PROCESAMIENTO SECUENCIAL:

ID: {incident_id}
DATOS: {json.dumps(alert_data, indent=2)}
EMAIL: {processing_context.get('email_recipient', 'engineer.education.colab@gmail.com')}

INSTRUCCIÓN CLARA: Ejecutar EXACTAMENTE estos 3 pasos:
1. alert_analyzer → análisis IOCs y determinar VERDADERO/FALSO POSITIVO
2. SI verdadero positivo → threat_analyzer → evaluación severidad y mitigación  
3. notification_agent → envío email final

TERMINAR después del paso 3. NO continuar."""
    
    print(f"🚀 Iniciando arquitectura supervisor para {incident_id}")
    print("🤖 Supervisor coordinará: alert_analyzer → threat_analyzer → notification_agent")
    print("🌐 Usando APIs reales: VirusTotal, Gmail, TavilySearch, AbuseIPDB")

    # Invocamos al Supervisor:
    try:
        # Ejecutar el workflow del supervisor:
        result = soc_workflow.invoke({
            "messages": [{"role": "user", "content": initial_message}]
        })

        # Extraer resultados de cada agente del historia de mensajes:
        analysis_result = _extract_agent_result(result, "alert_analyzer")
        threat_result = _extract_agent_result(result, "threat_analyzer")
        notification_result = _extract_agent_result(result, "notification_agent")

        # Determinar las herramientas utilizadas para los resultados
        tools_used = ["langgraph-supervisor", "create_supervisor"]

        # Herramientas externas utilizadas:
        if analysis_result and ("VIRUSTOTAL" in analysis_result or "VirusTotal" in analysis_result):
            tools_used.append("VirusTotal API")
        if analysis_result or threat_result:
            tools_used.append("TavilySearch API")
        if notification_result and ("GMAIL" in analysis_result or "Email" in notification_result):
            tools_used.append("Gmail API")

        final_result = {
            "incident_id": incident_id,
            "status": "completed", 
            "analysis_result": analysis_result or "No analysis found",
            "threat_assessment": threat_result or "No threat assessment performed",
            "notification_sent": notification_result or "No notification sent",
            "timestamp": datetime.now().isoformat(),
            "tools_used": tools_used,
            "supervisor_architecture": True,
            "apis_real": True,
            "processing_context": processing_context,
            "full_conversation": result.get("messages", [])
        }
        
        print(f"✅ Arquitectura supervisor completada para {incident_id}")
        print(f"🛠️ Herramientas utilizadas: {', '.join(tools_used)}")
        
        return final_result
        
    except Exception as e:
        print(f"❌ Error en arquitectura supervisor: {str(e)}")
        
        error_result = {
            "incident_id": incident_id,
            "status": "error",
            "error": str(e),
            "timestamp": datetime.now().isoformat(),
            "supervisor_architecture": True,
            "apis_real": True
        }
        
        return error_result

# Metodo interno:
# Esto va a extraer el resultado especifico de un agente del historial completo de mensajes:
def _extract_agent_result(workflow_result: dict, agent_name: str) -> str:
    try:
        messages = workflow_result.get("messages", [])

        # Buscamos los mensajes de un agente especifico:
        agent_messages = []
        for message in messages:
            # controlamos si tienen contenido y si el nombre del agente se encuentra dentro del propio mensaje:
            if hasattr(message, 'content') and agent_name in str(message).lower():
                # Lo concatenamos a los mensajes del agente:
                agent_messages.append(message.content)
            # En caso contrario: si se corresponde a un diccionario
            elif isinstance(message, dict):
                content = message.get('content', '')
                if agent_name is str(message).lower() or agent_name in content.lower():
                    agent_messages.append(content)
        
        # Retornar el ultimo mensaje del agente o concatenar si hay mutiples
        if agent_messages:
            return agent_messages[-1] if len(agent_messages) == 1 else "\n\n".join(agent_messages)
        
        # Si no hay cadena de mensajes: retornamos cadena vacia:
        return ""
    
    except Exception as e:
        print(f"Error extrayendo el resultado del agente: {agent_name}: {str(e)}" )
        return ""
    

