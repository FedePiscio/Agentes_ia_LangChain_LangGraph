import PyPDF2
from io import BytesIO

# Definimos funcion de procesamiento de PDFs:
def extraer_texto_pdf(archivo_pdf):
    # Usamos Try - Except para manejar posibles errores:
    try:
        # Proporcionamos los bytes del pdf que queremos leer para luego interpretarla:
        pdf_reader = PyPDF2.PdfReader(BytesIO(archivo_pdf.read()))
        # Inicializamos el texto vacio:
        texto_completo = ""
        # Como un PDF puede tener varias paginas las debemos recorrer todas:
        # Indicamos que itere por cada una de las paginas nos devuelva el numero y contenido de cada una:
        for numero_pagina, pagina in enumerate(pdf_reader.pages, 1):
            # Para extraer el texto:
            texto_pagina = pagina.extract_text()
            # Si despues de quitar los espacios en blanco, sigue quedano informacion: quiere decir que esa pagina contiene texto util. 
            if texto_pagina.strip():
                # Guardamos el texto en la variable: numero de pagina + texto
                texto_completo += f"\n--- PAGINA {numero_pagina} ---\n"
                texto_completo +=  texto_pagina + "\n"
        # Para no gastar recursos economicos por los espacios en blanco lo volvemos a eliminar espacios en blanco:
        texto_completo = texto_completo.strip()
        # El pdf no tene texto: es un pdf con errores: Generamos un Error:
        if not texto_completo:
            return "Error: El PDF parece estar vacio o contener solo imagenes."
        # Pasado todos los controles retornamos la variable actualizada:
        return texto_completo
    
    except Exception as e:
        return f"Error al procesar el archivo PDF: {str(e)}"
