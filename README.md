# ∂ OptimusCalc — Problemas de Optimización con Cálculo

App interactiva construida con **Streamlit** para explorar y resolver problemas de optimización
al nivel universitario (Cálculo I/II).

---

## 🚀 Instalación y ejecución

```bash
# 1. Crear entorno virtual (recomendado)
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Configurar la API Key de Anthropic
#    (necesaria solo para el modo IA)
export ANTHROPIC_API_KEY="sk-ant-..."   # Linux/Mac
set ANTHROPIC_API_KEY=sk-ant-...        # Windows

# 4. Lanzar la app
streamlit run app.py
```

Abre tu navegador en **http://localhost:8501**

---

## 📦 Estructura del proyecto

```
optimus_calc/
├── app.py                # Aplicación principal Streamlit
├── problems_library.py   # Biblioteca de problemas precargados
├── requirements.txt      # Dependencias Python
└── README.md             # Este archivo
```

---

## ✨ Características

| Función | Descripción |
|---|---|
| 📚 Biblioteca | 5 problemas clásicos listos con pasos detallados |
| 🤖 Resolver con IA | Ingresa cualquier problema y Claude lo resuelve |
| 📈 Gráfica | Función objetivo con punto crítico marcado |
| 📐 Diagrama | Representación geométrica del problema |
| 🎬 Animación | GIF del descenso hacia el mínimo/máximo |
| 🏷️ Etiquetas | Categorización por tipo de optimización |

---

## 📐 Problemas incluidos

1. **Terreno con cerca rectangular** — Minimizar costo (ladrillo + malla)
2. **Caja abierta de volumen máximo** — Recorte de lámina cuadrada
3. **Lata cilíndrica de mínimo material** — Cilindro cerrado óptimo
4. **Punto más cercano en una parábola** — Minimizar distancia
5. **Precio que maximiza el ingreso** — Función de demanda lineal

---

## ➕ Agregar nuevos problemas a la biblioteca

Edita `problems_library.py` y agrega un diccionario con esta estructura:

```python
{
    "title": "Nombre del problema",
    "category": "Categoría",
    "statement": "Enunciado completo...",
    "variables": "x = ...",
    "objective": "Minimizar / Maximizar ...",
    "constraint": "Restricción",
    "tags": ["Etiqueta1", "Etiqueta2"],
    "geometry_type": "fence_one_side" | "box_open" | None,
    "plot_config": {
        "f_expr": "expresión SymPy de C(x) o f(x)",
        "x_range": [x_min, x_max],
    },
    "steps": [
        {"title": "Paso 1", "content": "HTML con LaTeX $...$"},
        ...
    ],
    "answer": "Respuesta final en HTML/LaTeX",
}
```

---

## 🔑 API Key

La app usa la API de Anthropic solo en el modo **"Resolver con IA"**.
Sin API Key, la biblioteca de problemas funciona completamente sin conexión.

Obtén tu key en: https://console.anthropic.com
