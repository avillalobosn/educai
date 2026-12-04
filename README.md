<div align="center">

<img src="docs/assets/educai-banner.svg" alt="educAI: lenguaje, aula y evidencia. Análisis de la práctica docente verbal mediante modelos de lenguaje." width="100%">

# educAI

**¿Qué podemos aprender de las interacciones verbales en el aula?**

Una investigación sobre modelos de lenguaje para clasificar la práctica docente verbal en aulas chilenas.

![Python](https://img.shields.io/badge/Python-Análisis-3776AB?style=flat-square&logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Experimentos-F37626?style=flat-square&logo=jupyter&logoColor=white)
![LaTeX](https://img.shields.io/badge/LaTeX-Tesis-008080?style=flat-square&logo=latex&logoColor=white)
![Universidad de Valparaíso](https://img.shields.io/badge/Universidad_de_Valparaíso-Chile-163C70?style=flat-square)

[**Leer la tesis ↗**](template.pdf) · [**Explorar el análisis comparativo ↗**](datos/analisis_modelos.ipynb) · [**Reproducir el análisis ↗**](docs/REPRODUCIBILIDAD.md)

</div>

---

## La idea

Observar y analizar lo que ocurre en una clase requiere tiempo y trabajo de anotación. **educAI explora cómo los LLMs pueden apoyar ese proceso**, clasificando oraciones de interacciones docentes y contrastando sus respuestas con etiquetas humanas.

El repositorio reúne la memoria de título, los datos de los experimentos, los notebooks y las visualizaciones. La investigación compara **siete modelos** mediante exactitud, precisión, recall, F1, tiempos de inferencia y consistencia de las respuestas.

> **Trabajo de título · Ingeniería Civil Informática · Universidad de Valparaíso**<br>
> Alejandro Villalobos Naranjo · Profesor guía: Dr. Roberto Muñoz Soto · 2025

## Del audio a la evidencia

```mermaid
flowchart LR
    A[Grabaciones de clases] --> B[Transcripción con Whisper]
    B --> C[Oraciones de interacciones docentes]
    C --> D[Clasificación con LLMs]
    C --> E[Etiquetado humano]
    D --> F[Evaluación comparativa]
    E --> F
    F --> G[Métricas y visualizaciones]
```

La transcripción forma parte del flujo descrito en la tesis. Los análisis publicados parten de los CSV disponibles en el repositorio.

### Cinco categorías de interacción

| Categoría | Qué identifica |
| :--- | :--- |
| **Contenido de la clase** | Explicaciones e información sobre la materia. |
| **Fomento de la participación** | Invitaciones a preguntar, responder o participar. |
| **Refuerzo positivo** | Expresiones de validación y aliento. |
| **Expectativas positivas** | Expresiones de confianza en las capacidades del estudiante. |
| **Otra interacción** | Interacciones que no encajan en las categorías anteriores. |

## Resultados de la tesis

**gpt-oss-20b alcanzó la mayor exactitud y F1 ponderado; Qwen3-8B obtuvo el mayor F1 macro** entre los modelos evaluados.

| Modelo | Exactitud | F1 ponderado | F1 macro | Instancias válidas |
| :--- | ---: | ---: | ---: | ---: |
| **gpt-oss-20b** | **75,74 %** | **0,7518** | 0,3484 | 540 |
| **Qwen3-8B** | 73,42 % | 0,7393 | **0,3850** | 538 |
| Qwen3-4B | 62,55 % | 0,6581 | 0,2963 | 534 |
| DeepSeek-R1-0528-Qwen3-8B | 60,60 % | 0,6508 | 0,3182 | 533 |
| Mistral-7B-Instruct-v0.3 | 30,51 % | 0,3610 | 0,1872 | 531 |
| Qwen3-0.6B | 30,33 % | 0,3936 | 0,1601 | 478 |
| Llama-3.1-8B-Instruct | 19,28 % | 0,2520 | 0,1447 | 498 |

Fuente: [tablas de métricas por modelo](resultados/outputs/) y [tesis completa](template.pdf). El [notebook comparativo](datos/analisis_modelos.ipynb) reúne el análisis de los siete modelos.

**Cómo leer estos resultados.** Las métricas se calculan después de normalizar las respuestas y excluir las que no corresponden a una categoría válida; por eso el número de instancias difiere por modelo. El corpus está desbalanceado hacia «contenido de la clase», de modo que el F1 ponderado debe leerse junto al F1 macro y al desempeño por categoría. Son resultados de este experimento, con configuraciones de inferencia distintas, y no una garantía de desempeño en otras aulas.

<details>
<summary><strong>Ver la comparación gráfica de la tesis</strong></summary>

![Comparación de exactitud y F1 ponderado por modelo](imagenes/exactitud_vs_weightedf1.png)

</details>

## Empieza por aquí

| Si quieres… | Abre… |
| :--- | :--- |
| Entender la investigación completa | [Memoria de título en PDF](template.pdf) |
| Comparar todos los modelos | [Análisis comparativo](datos/analisis_modelos.ipynb) |
| Ejecutar el análisis con los CSV existentes | [Guía de reproducibilidad](docs/REPRODUCIBILIDAD.md) |
| Revisar cada modelo por separado | [Notebooks individuales](datos/notebooks/) |
| Inspeccionar las respuestas de los modelos | [CSV de resultados](datos/csvs/) |
| Encontrar los experimentos de inferencia | [Enlaces a Kaggle por modelo](kaggle.tex) |
| Consultar el prompt de clasificación | [Prompt de la tesis](prompt.tex) |

## Mapa del repositorio

```text
educai/
├── datos/
│   ├── analisis_modelos.ipynb      # Comparación de los siete modelos
│   ├── notebooks/                 # Análisis individuales e inferencia DeepSeek
│   ├── csvs/                      # Respuestas y tiempos por modelo
│   ├── 22_01_25_01_limpio.csv      # Referencia con etiquetas humanas
│   ├── funciones_gpt.py           # Utilidades para gpt-oss
│   └── manual_labeler.py          # Herramienta de anotación manual
├── docs/                          # Guía de ejecución y recursos visuales
├── imagenes/                      # Figuras de la investigación
├── resultados/                    # Análisis, discusión y tablas en LaTeX
├── experimentos/                  # Diseño experimental
├── implementacion/                # Hardware, software y estrategia
├── referencias.bib                # Bibliografía
├── template.tex                   # Documento principal en LaTeX
└── template.pdf                   # Memoria de título compilada
```

## Alcance y próximos pasos

El análisis se centra en la **dimensión verbal** de la práctica docente. La falta de contexto, la identificación del hablante y la escasez de ejemplos en algunas categorías limitan la clasificación. Las líneas futuras incluyen corpus más representativos, mayor contexto entre intervenciones y análisis multimodal.

Para los detalles, consulta la [discusión de resultados](resultados/discusion.tex) y las [conclusiones](conclusion/capitulo8.tex).

## Crédito de esta actualización

La renovación visual y documental de este repositorio, junto con los ajustes de reproducibilidad del notebook comparativo, fue realizada por **Codex, con GPT-6.1 Sol Medium y Codex harness**, a solicitud de Alejandro Villalobos Naranjo. Este crédito corresponde a la actualización del repositorio; la autoría de la tesis y de la investigación pertenece a Alejandro Villalobos Naranjo.

---

<div align="center">

**Alejandro Villalobos Naranjo**<br>
Escuela de Ingeniería Informática · Universidad de Valparaíso · Chile

[GitHub](https://github.com/avillalobosn) · [Tesis](template.pdf) · [Análisis](datos/analisis_modelos.ipynb)

</div>
