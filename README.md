#  educAI

Análisis automátizado multicategórico de la práctica docente verbal mediante LLMs de código abierto

---

## Descripción

Análisis de la práctica docente verbal utilizando **FOSS (Free and Open Source) Large Language Models** para clasificación automática y análisis multicategórico.

### Modelos utilizados

| Modelo | Variantes |
|--------|-----------|
| **GPT-OSS** |20B|
| **Qwen3** | 0.6B, 4B, 8B |
| **Llama 3.1** | 8B-Instruct |
| **Mistral** | 7B-Instruct-v0.3 |
| **DeepSeek** | R1-Qwen3-8B |

---

##  Estructura del proyecto

```
datos/
├── csvs/                          Resultados etiquetados por cada modelo
│   ├── resultados_gpt-oss-20b.csv
│   ├── resultados_qwen3-0dot6B.csv
│   ├── resultados_qwen3-4B.csv
│   ├── resultados_qwen3-8B.csv
│   ├── resultados_llama3dot1-8B-Instruct.csv
│   ├── resultados_Mistral-7B-Instruct-v0dot3.csv
│   └── resultados_DeepSeek-R1-0528-Qwen3-8B.csv
│
├── notebooks/                     Análisis y experimentos
│   ├── analisis_gpt_oss_20b.ipynb
│   ├── analisis_qwen3_8b.ipynb
│   ├── analisis_qwen3-0dot6B.ipynb
│   ├── analisis_llama3dot1-8B-Instruct.ipynb
│   ├── analisis_Mistral-7B-Instruct-v0dot3.ipynb
│   ├── qwen3-4b.ipynb
│   └── pruebas-modelo-no-entrenado.ipynb # corresponden a DeepSeek-R1-0528-Qwen3-8B
│
├── 22_01_2025_01_C2.csv          Datos crudos recolectados
├── funciones_gpt.py              Utilidades para GPT-OSS-20B
└── manual_labeler.py             Script de etiquetado manual
```

---

## Archivos LaTeX

Los demás archivos corresponden a la documentación completa del proyecto en LaTeX para compilar `template.pdf`.

> **Nota:** Los notebooks Kaggle utilizados para la inferencia de modelos se encuentran documentados en `kaggle.tex`




