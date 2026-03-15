"""
Biblioteca de problemas de optimización – Cálculo universitario (nivel I/II).
Cada problema incluye enunciado, pasos detallados, configuración de gráficas y geometría.
"""

PROBLEMS = [
    # ─────────────────────────────────────────────────────────────────────────
    # 1. TERRENO CON CERCA — Ejemplo del enunciado original
    # ─────────────────────────────────────────────────────────────────────────
    {
        "title": "Terreno con cerca rectangular",
        "category": "Geometría y costos",
        "statement": (
            "Un terreno se encuentra a un lado de una calle y se desea cercar una parte "
            "rectangular de 260 m², de modo que la cerca construida mida 1.5 m de alto. "
            "El lado que colinda con la calle debe ser de ladrillos ($500/m²) y los otros "
            "tres lados de malla ($200/m²). ¿Qué dimensiones minimizan el costo total y "
            "cuál es el costo mínimo?"
        ),
        "variables": "x = lado paralelo a la calle; y = lado perpendicular",
        "objective": "Minimizar C(x)",
        "constraint": "xy = 260",
        "tags": ["Minimización", "Restricción", "Geometría", "Costos"],
        "geometry_type": "fence_one_side",
        "plot_config": {
            "f_expr": "1.5*(500*x + 200*2*(260/x) + 200*x)",
            "x_range": [2, 55],
        },
        "steps": [
            {
                "title": "Identificar variables y restricción",
                "content": (
                    "Sea $x$ el largo del lado paralelo a la calle (ladrillo) e "
                    "$y$ el largo de cada lado perpendicular (malla).<br>"
                    "La restricción de área impone: $xy = 260 \\Rightarrow y = \\dfrac{260}{x}$"
                ),
            },
            {
                "title": "Construir la función objetivo",
                "content": (
                    "El costo depende del área de cada sección de cerca (largo × altura 1.5 m):<br><br>"
                    "• Lado ladrillo (1 lado × largo $x$): $\\;C_{\\text{ladr}} = 500 \\cdot 1.5x = 750x$<br>"
                    "• Lados malla (2 lados perp. + 1 lado opuesto): $\\;C_{\\text{malla}} = 200 \\cdot 1.5(2y + x) = 300(2y+x)$<br><br>"
                    "$$C = 750x + 300(2y + x) = 750x + 600y + 300x = 1050x + 600y$$"
                ),
            },
            {
                "title": "Sustituir la restricción",
                "content": (
                    "Sustituimos $y = \\dfrac{260}{x}$ en $C$:<br><br>"
                    "$$C(x) = 1050x + 600 \\cdot \\frac{260}{x} = 1050x + \\frac{156{,}000}{x}$$<br><br>"
                    "Ahora $C$ es función de una sola variable, definida para $x > 0$."
                ),
            },
            {
                "title": "Primera derivada e igualación a cero",
                "content": (
                    "$$C'(x) = 1050 - \\frac{156{,}000}{x^2}$$<br><br>"
                    "Igualamos $C'(x) = 0$:<br>"
                    "$$1050 = \\frac{156{,}000}{x^2} "
                    "\\Rightarrow x^2 = \\frac{156{,}000}{1050} \\approx 148.57$$<br>"
                    "$$\\boxed{x^* = \\sqrt{148.57} \\approx 12.19 \\text{ m}}$$"
                ),
            },
            {
                "title": "Verificar con la segunda derivada",
                "content": (
                    "$$C''(x) = \\frac{312{,}000}{x^3}$$<br><br>"
                    "Para $x > 0$, se tiene $C''(x) > 0$, lo que confirma que $x^* \\approx 12.19$ "
                    "es un <strong>mínimo</strong>."
                ),
            },
            {
                "title": "Calcular y y el costo mínimo",
                "content": (
                    "$$y^* = \\frac{260}{12.19} \\approx 21.33 \\text{ m}$$<br><br>"
                    "$$C(x^*) = 1050(12.19) + \\frac{156{,}000}{12.19} \\approx 12{,}800 + 12{,}797 \\approx \\$25{,}597$$"
                ),
            },
        ],
        "answer": (
            "Las dimensiones óptimas son $x^* \\approx 12.19$ m (lado calle) y $y^* \\approx 21.33$ m "
            "(lados perpendiculares). El costo mínimo es aproximadamente <strong>$25,597</strong>."
        ),
    },

    # ─────────────────────────────────────────────────────────────────────────
    # 2. CAJA ABIERTA
    # ─────────────────────────────────────────────────────────────────────────
    {
        "title": "Caja abierta de volumen máximo",
        "category": "Geometría y costos",
        "statement": (
            "De una lámina cuadrada de cartón de 12 cm por lado se recortan cuadros iguales "
            "en las cuatro esquinas y se doblan las orillas hacia arriba para formar una caja "
            "sin tapa. ¿Cuál debe ser el lado del cuadro recortado para maximizar el volumen?"
        ),
        "variables": "x = lado del cuadro recortado (cm)",
        "objective": "Maximizar V(x)",
        "constraint": "0 < x < 6",
        "tags": ["Maximización", "Volumen", "Caja abierta"],
        "geometry_type": "box_open",
        "plot_config": {
            "f_expr": "x*(12-2*x)**2",
            "x_range": [0.2, 5.8],
        },
        "steps": [
            {
                "title": "Establecer la función de volumen",
                "content": (
                    "Al recortar un cuadro de lado $x$ en cada esquina y doblar:<br>"
                    "• Base: $(12 - 2x) \\times (12 - 2x)$<br>"
                    "• Altura: $x$<br><br>"
                    "$$V(x) = x(12-2x)^2, \\quad 0 < x < 6$$"
                ),
            },
            {
                "title": "Expandir la función",
                "content": (
                    "$$V(x) = x(144 - 48x + 4x^2) = 144x - 48x^2 + 4x^3$$"
                ),
            },
            {
                "title": "Primera derivada",
                "content": (
                    "$$V'(x) = 144 - 96x + 12x^2 = 12(x^2 - 8x + 12) = 12(x-2)(x-6)$$<br><br>"
                    "Puntos críticos: $x = 2$ y $x = 6$ (descartamos $x=6$ pues está fuera del dominio)."
                ),
            },
            {
                "title": "Verificar con la segunda derivada",
                "content": (
                    "$$V''(x) = -96 + 24x \\Rightarrow V''(2) = -96 + 48 = -48 < 0$$<br><br>"
                    "$V''(2) < 0$ confirma que $x = 2$ es un <strong>máximo</strong>."
                ),
            },
            {
                "title": "Calcular el volumen máximo",
                "content": (
                    "$$V(2) = 2(12 - 4)^2 = 2 \\cdot 64 = 128 \\text{ cm}^3$$"
                ),
            },
        ],
        "answer": (
            "El cuadro recortado debe tener $x^* = 2$ cm de lado. "
            "La caja resultante mide $8 \\times 8 \\times 2$ cm con volumen máximo de <strong>128 cm³</strong>."
        ),
    },

    # ─────────────────────────────────────────────────────────────────────────
    # 3. LATA CILÍNDRICA
    # ─────────────────────────────────────────────────────────────────────────
    {
        "title": "Lata cilíndrica de mínimo material",
        "category": "Geometría y costos",
        "statement": (
            "Se desea fabricar una lata cilíndrica cerrada con un volumen de $500\\pi$ cm³. "
            "¿Cuáles son las dimensiones del cilindro (radio $r$ y altura $h$) que minimizan "
            "la cantidad de material utilizado (área superficial total)?"
        ),
        "variables": "r = radio de la base (cm)",
        "objective": "Minimizar A(r)",
        "constraint": "V = 500π cm³",
        "tags": ["Minimización", "Cilindro", "Área superficial"],
        "geometry_type": None,
        "plot_config": {
            "f_expr": "2*3.14159*x**2 + 2*3.14159*x*(500/x**2)",
            "x_range": [1, 20],
        },
        "steps": [
            {
                "title": "Área superficial total del cilindro",
                "content": (
                    "Un cilindro cerrado tiene dos tapas circulares y una superficie lateral:<br><br>"
                    "$$A = 2\\pi r^2 + 2\\pi r h$$"
                ),
            },
            {
                "title": "Usar la restricción de volumen",
                "content": (
                    "$$V = \\pi r^2 h = 500\\pi \\Rightarrow h = \\frac{500}{r^2}$$"
                ),
            },
            {
                "title": "Función objetivo en una variable",
                "content": (
                    "$$A(r) = 2\\pi r^2 + 2\\pi r \\cdot \\frac{500}{r^2} = 2\\pi r^2 + \\frac{1000\\pi}{r}$$"
                ),
            },
            {
                "title": "Primera derivada e igualación a cero",
                "content": (
                    "$$A'(r) = 4\\pi r - \\frac{1000\\pi}{r^2} = 0$$<br>"
                    "$$4r = \\frac{1000}{r^2} \\Rightarrow r^3 = 250 \\Rightarrow r^* = \\sqrt[3]{250} \\approx 6.30 \\text{ cm}$$"
                ),
            },
            {
                "title": "Calcular h y verificar",
                "content": (
                    "$$h^* = \\frac{500}{(6.30)^2} \\approx 12.60 \\text{ cm} = 2r^*$$<br><br>"
                    "El cilindro óptimo satisface $h = 2r$, es decir, la altura iguala al diámetro. "
                    "$A''(r) = 4\\pi + \\frac{2000\\pi}{r^3} > 0$: confirmado mínimo."
                ),
            },
        ],
        "answer": (
            "Radio óptimo $r^* \\approx 6.30$ cm, altura $h^* \\approx 12.60$ cm. "
            "El área superficial mínima es $A \\approx 748.6\\pi$ cm². La lata ideal tiene $h = 2r$."
        ),
    },

    # ─────────────────────────────────────────────────────────────────────────
    # 4. PUNTO MÁS CERCANO EN UNA PARÁBOLA
    # ─────────────────────────────────────────────────────────────────────────
    {
        "title": "Punto más cercano en una parábola",
        "category": "Distancias y curvas",
        "statement": (
            "Encuentra el punto de la parábola $y = x^2$ que está más cercano al punto $(3, 0)$."
        ),
        "variables": "x = abscisa del punto en y = x²",
        "objective": "Minimizar D²(x)",
        "constraint": "Punto sobre y = x²",
        "tags": ["Minimización", "Distancia", "Parábola"],
        "geometry_type": None,
        "plot_config": {
            "f_expr": "(x - 3)**2 + x**4",
            "x_range": [0.5, 3.5],
        },
        "steps": [
            {
                "title": "Plantear la distancia al cuadrado",
                "content": (
                    "Para un punto $(x, x^2)$ sobre la parábola, la distancia al cuadrado a $(3,0)$ es:<br>"
                    "$$D^2(x) = (x-3)^2 + (x^2-0)^2 = (x-3)^2 + x^4$$"
                ),
            },
            {
                "title": "Expandir y derivar",
                "content": (
                    "$$D^2(x) = x^2 - 6x + 9 + x^4$$<br>"
                    "$$\\frac{d(D^2)}{dx} = 2x - 6 + 4x^3$$"
                ),
            },
            {
                "title": "Resolver la ecuación cúbica numéricamente",
                "content": (
                    "Igualamos a cero: $4x^3 + 2x - 6 = 0$.<br>"
                    "Dividiendo entre 2: $2x^3 + x - 3 = 0$.<br>"
                    "Por inspección, $x=1$ es raíz: $2(1)+1-3 = 0$ ✓<br>"
                    "Factorizando: $(x-1)(2x^2+2x+3) = 0$. El discriminante de $2x^2+2x+3$ es negativo → única raíz real: $x^* = 1$."
                ),
            },
            {
                "title": "Confirmar mínimo y calcular punto",
                "content": (
                    "$D''(1) = 2 + 12(1)^2 = 14 > 0$ → mínimo.<br><br>"
                    "Punto más cercano: $(1, 1^2) = (1, 1)$.<br>"
                    "$$D = \\sqrt{(1-3)^2 + 1^2} = \\sqrt{5} \\approx 2.24$$"
                ),
            },
        ],
        "answer": (
            "El punto de la parábola más cercano a $(3,0)$ es $\\mathbf{(1,1)}$, "
            "a una distancia de $\\sqrt{5} \\approx 2.24$ unidades."
        ),
    },

    # ─────────────────────────────────────────────────────────────────────────
    # 5. INGRESOS MÁXIMOS
    # ─────────────────────────────────────────────────────────────────────────
    {
        "title": "Precio que maximiza el ingreso",
        "category": "Economía y negocios",
        "statement": (
            "Una empresa vende $q$ unidades al precio $p = 120 - 0.5q$ (función de demanda). "
            "¿Cuántas unidades debe producir y a qué precio para maximizar el ingreso total?"
        ),
        "variables": "q = cantidad producida (unidades)",
        "objective": "Maximizar I(q) = p·q",
        "constraint": "p = 120 − 0.5q",
        "tags": ["Maximización", "Ingreso", "Economía", "Demanda"],
        "geometry_type": None,
        "plot_config": {
            "f_expr": "q*(120 - 0.5*q)",
            "x_range": [10, 230],
        },
        "steps": [
            {
                "title": "Función de ingreso total",
                "content": (
                    "$$I(q) = p \\cdot q = (120 - 0.5q)q = 120q - 0.5q^2$$"
                ),
            },
            {
                "title": "Ingreso marginal (primera derivada)",
                "content": (
                    "$$I'(q) = 120 - q$$<br>"
                    "Igualamos a cero: $120 - q = 0 \\Rightarrow q^* = 120$"
                ),
            },
            {
                "title": "Verificar máximo",
                "content": (
                    "$$I''(q) = -1 < 0 \\Rightarrow \\text{máximo confirmado}$$"
                ),
            },
            {
                "title": "Precio y ingreso óptimo",
                "content": (
                    "$$p^* = 120 - 0.5(120) = 60 \\text{ u.m.}$$<br>"
                    "$$I^* = 60 \\times 120 = \\$7{,}200$$"
                ),
            },
        ],
        "answer": (
            "La empresa debe producir $q^* = 120$ unidades al precio $p^* = \\$60$, "
            "obteniendo un ingreso máximo de <strong>$7,200</strong>."
        ),
    },
]
