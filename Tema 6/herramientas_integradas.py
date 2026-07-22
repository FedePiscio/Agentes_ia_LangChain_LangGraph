from langchain_community.tools import DuckDuckGoSearchRun

search = DuckDuckGoSearchRun()

respuesta = search.invoke("Spain")
print(respuesta)
