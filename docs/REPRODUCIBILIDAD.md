# Reproducir el análisis de educAI

La entrada principal es [`datos/analisis_modelos.ipynb`](../datos/analisis_modelos.ipynb): carga los resultados de los siete modelos, analiza sus tiempos, normaliza las respuestas y compara las predicciones con las etiquetas humanas.

## Preparar el entorno

Desde la raíz de una copia del repositorio:

```bash
git clone https://github.com/avillalobosn/educai.git
cd educai
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-analysis.txt
cd datos
jupyter lab analisis_modelos.ipynb
```

En Windows, activa el entorno con `.venv\Scripts\activate` en lugar del comando `source`.

Selecciona el kernel del entorno y ejecuta las celdas en orden. El directorio de trabajo debe ser `datos/`, para que `csvs/`, `22_01_25_01_limpio.csv` y `../imagenes/` se resuelvan correctamente. Los gráficos se guardan en `imagenes/` y pueden reemplazar figuras existentes; usa una copia de trabajo para experimentar.

`requirements-analysis.txt` lista las dependencias del análisis de CSV, sin fijar versiones exactas (Matplotlib requiere 3.9 o superior). No reconstruye el entorno histórico de la tesis ni incluye las dependencias de inferencia.

## Datos de entrada y evaluación

| Archivo o directorio | Contenido |
| :--- | :--- |
| [`22_01_25_01_limpio.csv`](../datos/22_01_25_01_limpio.csv) | Oraciones con tiempos `start`/`end`, texto y `etiqueta` humana. |
| [`csvs/`](../datos/csvs/) | Predicciones `respuesta`, texto, tiempo de inferencia y, cuando existe, `cot` por modelo. |
| [`notebooks/`](../datos/notebooks/) | Análisis individuales y experimentos adicionales. |

El notebook une las predicciones con las etiquetas humanas **por índice de fila**. Al usar otros datos, conserva el orden y la correspondencia entre ambos archivos; una reordenación independiente invalidaría la comparación.

Las respuestas se convierten a minúsculas y se normalizan eliminando tildes, símbolos y espacios adicionales. Luego se separan las respuestas fuera de las cinco categorías válidas. Las métricas de clasificación se calculan sobre las respuestas válidas; consulta también los gráficos de respuestas excluidas.

La exactitud y el F1 ponderado pueden reflejar el predominio de «contenido de la clase». Para interpretar los resultados, revisa además el F1 macro, el soporte y las métricas por categoría en las [tablas de la tesis](../resultados/outputs/).

La detección del idioma de las trazas con `langid` es automática. Esas trazas son salidas generadas por los modelos y no demuestran por sí solas la corrección de una predicción.

## Inferencia de los modelos

El análisis de CSV no requiere cargar los LLMs. Para regenerar sus respuestas, consulta los notebooks de Kaggle referenciados en [`kaggle.tex`](../kaggle.tex). Allí se documentan los experimentos de DeepSeek, Qwen3 (0.6B, 4B y 8B), Llama, Mistral y gpt-oss.

El entorno experimental descrito en la tesis utilizó dos NVIDIA Tesla T4 de 16 GB. Los modelos emplean configuraciones y herramientas diferentes, incluidas Transformers y Ollama; revisa cada notebook para conocer sus requisitos, acceso a pesos y rutas de entrada. No se incluye aquí un comando único para ejecutar toda la inferencia.

## Documento de tesis

La memoria compilada está disponible en [`template.pdf`](../template.pdf). La fuente principal es [`template.tex`](../template.tex), con bibliografía en [`referencias.bib`](../referencias.bib).

La compilación desde una copia limpia requiere revisar la plantilla: `paquetes.tex` solicita `templateICI.sty`, mientras que el archivo disponible se llama `templaceICI.sty.tex`. El PDF publicado permite consultar el trabajo sin recompilar. Esta actualización no modifica las fuentes académicas.
