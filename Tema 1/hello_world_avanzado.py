from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
#from langchain.chains import LLMChain

# Inicializamos el LLM:
chat = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)


plantilla = PromptTemplate(
    input_variables = ["nombre"],
    template="Saluda al usuario con su nombre.\nNombre del usurio: {nombre}\nAsistente: "
)

# chain = LLMChain(llm=chat, prompt=plantilla)

chain = plantilla | chat

#resultado = chain.run(nombre="Carlos")

resultado = chain.invoke({"nombre": "Carlos"})

# print(resultado)

print(resultado.content)

