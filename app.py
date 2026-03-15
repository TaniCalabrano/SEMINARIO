import streamlit as st
import streamlit.components.v1 as components
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
import sympy as sp
import json
import requests
import io
import base64
from problems_library import PROBLEMS

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="OptimusCalc",
    page_icon="∂",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=IBM+Plex+Mono:wght@400;600&family=Source+Serif+4:opsz,wght@8..60,300;8..60,400;8..60,600&display=swap');

:root {
    --ink:     #1a1612;
    --cream:   #f5f0e8;
    --amber:   #c8772a;
    --rust:    #8b3a1e;
    --sage:    #4a6741;
    --slate:   #3d4f5c;
    --paper:   #faf7f2;
    --border:  #d4c9b8;
}

html, body, [data-testid="stApp"] {
    background-color: var(--paper) !important;
    color: var(--ink) !important;
}

[data-testid="stSidebar"] {
    background: var(--ink) !important;
    border-right: 3px solid var(--amber);
}
[data-testid="stSidebar"] * { color: var(--cream) !important; }
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stRadio label { color: var(--cream) !important; }

h1, h2, h3 { font-family: 'Playfair Display', serif !important; }
h1 { color: var(--rust) !important; font-size: 2.4rem !important; letter-spacing: -0.5px; }
h2 { color: var(--slate) !important; border-bottom: 2px solid var(--amber); padding-bottom: 6px; }
h3 { color: var(--amber) !important; }

p, li, label, .stMarkdown {
    font-family: 'Source Serif 4', serif !important;
    font-size: 1.02rem !important;
    line-height: 1.75 !important;
}

code, .stCode, pre {
    font-family: 'IBM Plex Mono', monospace !important;
    background: var(--cream) !important;
    border: 1px solid var(--border) !important;
    color: var(--rust) !important;
}

.step-card {
    background: white;
    border-left: 4px solid var(--amber);
    border-radius: 0 8px 8px 0;
    padding: 16px 20px;
    margin: 10px 0;
    box-shadow: 2px 2px 8px rgba(0,0,0,0.06);
}
.step-number {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.7rem;
    font-weight: 600;
    color: var(--amber);
    text-transform: uppercase;
    letter-spacing: 2px;
}
.step-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.1rem;
    font-weight: 700;
    color: var(--slate);
    margin: 2px 0 8px 0;
}
.step-content {
    font-family: 'Source Serif 4', serif;
    color: var(--ink);
    font-size: 0.97rem;
}

.problem-card {
    background: white;
    border: 1px solid var(--border);
    border-top: 4px solid var(--rust);
    border-radius: 4px;
    padding: 20px 24px;
    margin-bottom: 20px;
    box-shadow: 0 2px 12px rgba(0,0,0,0.05);
}

.answer-box {
    background: linear-gradient(135deg, var(--sage) 0%, #2d4a2a 100%);
    color: white !important;
    padding: 20px 24px;
    border-radius: 8px;
    margin: 12px 0;
    font-family: 'Playfair Display', serif;
    font-size: 1.15rem;
}
.answer-box * { color: white !important; }

.tag {
    display: inline-block;
    background: var(--cream);
    border: 1px solid var(--border);
    color: var(--slate);
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.72rem;
    padding: 2px 8px;
    border-radius: 3px;
    margin: 2px;
    font-weight: 600;
    letter-spacing: 0.5px;
    text-transform: uppercase;
}

.stButton button {
    background: var(--rust) !important;
    color: white !important;
    border: none !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-weight: 600 !important;
    letter-spacing: 1px !important;
    border-radius: 4px !important;
    padding: 8px 20px !important;
    transition: all 0.2s !important;
}
.stButton button:hover {
    background: var(--amber) !important;
    transform: translateY(-1px);
    box-shadow: 0 4px 12px rgba(200,119,42,0.3) !important;
}

.stTextArea textarea {
    font-family: 'Source Serif 4', serif !important;
    border: 1px solid var(--border) !important;
    border-radius: 4px !important;
    background: white !important;
}
.stTextArea textarea:focus {
    border-color: var(--amber) !important;
    box-shadow: 0 0 0 2px rgba(200,119,42,0.2) !important;
}

div[data-testid="stExpander"] {
    border: 1px solid var(--border) !important;
    border-radius: 6px !important;
    background: white !important;
}

.sidebar-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.5rem;
    font-style: italic;
    color: var(--amber) !important;
    margin-bottom: 4px;
}
.sidebar-sub {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 2px;
    color: #a09080 !important;
    text-transform: uppercase;
}

.metric-box {
    background: var(--cream);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 14px 18px;
    text-align: center;
}
.metric-label {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.68rem;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    color: var(--slate);
}
.metric-value {
    font-family: 'Playfair Display', serif;
    font-size: 1.6rem;
    color: var(--rust);
    font-weight: 700;
}
</style>
""", unsafe_allow_html=True)


# ── Helpers ───────────────────────────────────────────────────────────────────
STEP_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;1,400&family=IBM+Plex+Mono:wght@600&family=Source+Serif+4:opsz,wght@8..60,400&display=swap');
body { margin:0; padding:4px 2px; background:transparent; }
.step-card {
    background: #ffffff;
    border-left: 4px solid #c8772a;
    border-radius: 0 8px 8px 0;
    padding: 14px 18px;
    margin: 8px 0;
    box-shadow: 2px 2px 8px rgba(0,0,0,0.06);
    font-family: 'Source Serif 4', serif;
}
.step-number {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.68rem;
    font-weight: 600;
    color: #c8772a;
    text-transform: uppercase;
    letter-spacing: 2px;
    margin-bottom: 3px;
}
.step-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.05rem;
    font-weight: 700;
    color: #3d4f5c;
    margin: 0 0 8px 0;
}
.step-content {
    font-family: 'Source Serif 4', serif;
    color: #1a1612;
    font-size: 0.97rem;
    line-height: 1.8;
}
.answer-box {
    background: linear-gradient(135deg, #4a6741 0%, #2d4a2a 100%);
    color: white;
    padding: 18px 22px;
    border-radius: 8px;
    margin: 14px 0 4px 0;
    font-family: 'Playfair Display', serif;
    font-size: 1.1rem;
    line-height: 1.7;
}
mjx-container { color: #1a1612 !important; }
.answer-box mjx-container { color: white !important; }
</style>
"""

def render_steps_with_mathjax(steps: list, answer: str):
    """Render all steps + answer in a single iframe with MathJax loaded once."""
    cards_html = ""
    for i, step in enumerate(steps, 1):
        cards_html += f"""
        <div class="step-card">
            <div class="step-number">Paso {i}</div>
            <div class="step-title">{step['title']}</div>
            <div class="step-content">{step['content']}</div>
        </div>"""

    answer_html = f"""
    <div class="answer-box">
        ✓ &nbsp;<strong>Respuesta final:</strong><br>{answer}
    </div>"""

    full_html = f"""<!DOCTYPE html>
<html>
<head>
{STEP_CSS}
<script>
MathJax = {{
  tex: {{
    inlineMath: [['$', '$'], ['\\\\(', '\\\\)']],
    displayMath: [['$$', '$$'], ['\\\\[', '\\\\]']],
    packages: {{'[+]': ['ams']}}
  }},
  options: {{ skipHtmlTags: ['script','noscript','style','textarea','pre'] }},
  startup: {{ typeset: true }}
}};
</script>
<script id="MathJax-script" async
  src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js">
</script>
</head>
<body>
{cards_html}
{answer_html}
</body>
</html>"""

    # Height: ~160px per step + 120px for answer
    height = len(steps) * 160 + 140
    components.html(full_html, height=height, scrolling=True)


def render_tags(tags):
    html = "".join(f'<span class="tag">{t}</span>' for t in tags)
    st.markdown(html, unsafe_allow_html=True)


# ── Plot helpers ───────────────────────────────────────────────────────────────
def fig_to_b64(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=130, bbox_inches="tight",
                facecolor=fig.get_facecolor())
    buf.seek(0)
    return base64.b64encode(buf.read()).decode()


def plot_objective(problem):
    """Plot objective function and highlight minimum."""
    cfg = problem.get("plot_config", {})
    x_sym = sp.Symbol("x")
    f_expr = sp.sympify(cfg.get("f_expr", "x"))
    f = sp.lambdify(x_sym, f_expr, "numpy")

    x_min_val = float(sp.solve(sp.diff(f_expr, x_sym), x_sym)[0])
    y_min_val = float(f_expr.subs(x_sym, x_min_val))

    x_lo, x_hi = cfg.get("x_range", [1, 50])
    xs = np.linspace(x_lo, x_hi, 500)

    fig, ax = plt.subplots(figsize=(7, 4))
    fig.patch.set_facecolor("#faf7f2")
    ax.set_facecolor("#faf7f2")

    ax.plot(xs, f(xs), color="#8b3a1e", linewidth=2.5, label="C(x) — Costo total")
    ax.axvline(x_min_val, color="#c8772a", linestyle="--", linewidth=1.5,
               label=f"x* = {x_min_val:.2f}")
    ax.scatter([x_min_val], [y_min_val], color="#4a6741", s=100, zorder=5,
               label=f"Mínimo = ${y_min_val:,.0f}")

    ax.set_xlabel("x (metros)", fontsize=10)
    ax.set_ylabel("Costo ($)", fontsize=10)
    ax.set_title("Función Objetivo — Costo Total", fontsize=12,
                 fontfamily="serif", color="#3d4f5c")
    ax.legend(fontsize=9)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(alpha=0.3, linestyle=":")
    plt.tight_layout()
    return fig


def plot_geometry(problem):
    """Draw a geometric diagram for the specific problem."""
    ptype = problem.get("geometry_type", "rectangle")
    fig, ax = plt.subplots(figsize=(6, 4.5))
    fig.patch.set_facecolor("#faf7f2")
    ax.set_facecolor("#faf7f2")
    ax.set_xlim(-0.5, 8)
    ax.set_ylim(-1.2, 5.5)
    ax.axis("off")

    if ptype == "fence_one_side":
        # Street
        ax.add_patch(patches.FancyBboxPatch((0, -1), 7.5, 0.8,
                     boxstyle="round,pad=0.05", fc="#d4c9b8", ec="#a09080", lw=1.5))
        ax.text(3.75, -0.62, "CALLE", ha="center", va="center",
                fontsize=9, fontfamily="monospace", color="#5a4a3a", fontweight="bold")

        # Brick side (bottom, facing street)
        ax.add_patch(patches.FancyBboxPatch((1, 0), 5.5, 0.25,
                     boxstyle="square,pad=0", fc="#8b3a1e", ec="#5a2010", lw=1.5))
        for bx in np.arange(1.2, 6.5, 0.4):
            ax.plot([bx, bx], [0, 0.25], color="#5a2010", lw=0.8)
        ax.text(3.75, 0.12, "LADRILLO", ha="center", va="center",
                fontsize=7.5, color="white", fontweight="bold", fontfamily="monospace")

        # Mesh sides (left, right, top)
        for x0, y0, w, h in [(1, 0.25, 0.15, 3.5), (6.35, 0.25, 0.15, 3.5)]:
            ax.add_patch(patches.FancyBboxPatch((x0, y0), w, h,
                         boxstyle="square,pad=0", fc="#4a6741", ec="#2d4a2a", lw=1.5, alpha=0.8))
        ax.add_patch(patches.FancyBboxPatch((1, 3.6), 5.5, 0.15,
                     boxstyle="square,pad=0", fc="#4a6741", ec="#2d4a2a", lw=1.5, alpha=0.8))
        ax.text(3.75, 4.05, "MALLA", ha="center", va="center",
                fontsize=7.5, color="#2d4a2a", fontweight="bold", fontfamily="monospace")

        # Interior
        ax.add_patch(patches.Rectangle((1.15, 0.25), 5.2, 3.35,
                     fc="#c8e6c9", ec="none", alpha=0.35))
        ax.text(3.75, 1.9, "Área = 260 m²", ha="center", va="center",
                fontsize=10, fontfamily="serif", color="#2d4a2a", style="italic")

        # Dimension arrows
        ax.annotate("", xy=(6.5, -0.05), xytext=(1, -0.05),
                    arrowprops=dict(arrowstyle="<->", color="#3d4f5c", lw=1.5))
        ax.text(3.75, -0.35, "x", ha="center", fontsize=11,
                fontfamily="serif", style="italic", color="#3d4f5c")
        ax.annotate("", xy=(7.2, 3.75), xytext=(7.2, 0.25),
                    arrowprops=dict(arrowstyle="<->", color="#3d4f5c", lw=1.5))
        ax.text(7.5, 1.9, "y", ha="center", fontsize=11,
                fontfamily="serif", style="italic", color="#3d4f5c")

        ax.text(3.75, 5.1, "Terreno con cerca rectangular", ha="center",
                fontsize=11, fontfamily="serif", color="#1a1612", fontweight="bold")

    elif ptype == "box_open":
        # Open box from sheet
        ax.add_patch(patches.Rectangle((0.5, 0.5), 5, 3.5, fc="#f5f0e8",
                     ec="#8b3a1e", lw=2, linestyle="--"))
        ax.add_patch(patches.Rectangle((1, 1), 4, 2.5, fc="#c8e6c9", ec="#4a6741", lw=2))
        corners = [(0.5, 0.5), (1, 1), (5.5, 0.5), (5, 1), (0.5, 4), (1, 3.5), (5.5, 4), (5, 3.5)]
        for i in range(0, len(corners), 2):
            ax.plot([corners[i][0], corners[i+1][0]], [corners[i][1], corners[i+1][1]],
                    color="#c8772a", lw=2)
        ax.text(3, 2.25, "Base", ha="center", va="center", fontsize=10,
                fontfamily="serif", color="#2d4a2a", style="italic")
        ax.text(3, 5.1, "Caja abierta desde lámina plana", ha="center",
                fontsize=11, fontfamily="serif", color="#1a1612", fontweight="bold")

    else:
        ax.text(3.5, 2.5, "Diagrama no disponible\npara este problema",
                ha="center", va="center", fontsize=12, fontfamily="serif",
                color="#8b3a1e", style="italic")

    plt.tight_layout()
    return fig


def animate_optimization(problem):
    """Create frame-by-frame animation of the optimization."""
    cfg = problem.get("plot_config", {})
    x_sym = sp.Symbol("x")
    f_expr = sp.sympify(cfg.get("f_expr", "x**2"))
    f = sp.lambdify(x_sym, f_expr, "numpy")
    x_min_val = float(sp.solve(sp.diff(f_expr, x_sym), x_sym)[0])

    x_lo, x_hi = cfg.get("x_range", [1, 50])
    xs = np.linspace(x_lo, x_hi, 500)

    # Simulate gradient descent path
    x_path = [x_hi * 0.85]
    lr = 0.04
    for _ in range(60):
        grad = float(sp.diff(f_expr, x_sym).subs(x_sym, x_path[-1]))
        x_next = x_path[-1] - lr * grad
        x_next = max(x_lo + 0.1, min(x_hi - 0.1, x_next))
        x_path.append(x_next)
        if abs(x_next - x_min_val) < 0.5:
            break
    x_path.append(x_min_val)

    fig, ax = plt.subplots(figsize=(7, 4))
    fig.patch.set_facecolor("#faf7f2")
    ax.set_facecolor("#faf7f2")
    ax.plot(xs, f(xs), color="#8b3a1e", linewidth=2.5, zorder=1)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(alpha=0.3, linestyle=":")
    ax.set_xlabel("x", fontsize=10)
    ax.set_ylabel("C(x)", fontsize=10)
    ax.set_title("Descenso hacia el mínimo", fontsize=11, fontfamily="serif", color="#3d4f5c")

    point, = ax.plot([], [], "o", color="#c8772a", markersize=10, zorder=5)
    vline  = ax.axvline(x=x_path[0], color="#c8772a", linestyle="--", alpha=0.4)
    trail, = ax.plot([], [], "-", color="#c8772a", alpha=0.4, lw=1.5, zorder=4)

    trail_x, trail_y = [], []

    def update(frame):
        xv = x_path[min(frame, len(x_path)-1)]
        yv = float(f(xv))
        point.set_data([xv], [yv])
        vline.set_xdata([xv])
        trail_x.append(xv); trail_y.append(yv)
        trail.set_data(trail_x, trail_y)
        return point, vline, trail

    anim = FuncAnimation(fig, update, frames=len(x_path)+5,
                         interval=120, blit=True, repeat=False)

    buf = io.BytesIO()
    anim.save(buf, writer="pillow", fps=10, dpi=110)
    buf.seek(0)
    b64 = base64.b64encode(buf.read()).decode()
    plt.close(fig)
    return b64


# ── AI solver ─────────────────────────────────────────────────────────────────
def solve_with_ai(problem_text: str) -> str:
    payload = {
        "model": "claude-sonnet-4-20250514",
        "max_tokens": 1000,
        "system": (
            "Eres un profesor experto en Cálculo universitario (nivel I/II). "
            "El usuario te dará un problema de optimización. Responde SOLO con JSON válido "
            "(sin bloques de código, sin texto extra) con esta estructura:\n"
            '{"title": "...", "statement": "...", "variables": "...", '
            '"objective": "...", "constraint": "...", '
            '"steps": [{"title": "...", "content": "..."}], '
            '"answer": "...", "tags": ["..."]}\n'
            "Los steps deben ser al menos 6, detallados, con LaTeX en notación $...$. "
            "El campo answer debe ser la respuesta final clara y precisa."
        ),
        "messages": [{"role": "user", "content": problem_text}],
    }
    resp = requests.post(
        "https://api.anthropic.com/v1/messages",
        headers={"Content-Type": "application/json"},
        json=payload,
        timeout=60,
    )
    data = resp.json()
    raw = "".join(b.get("text", "") for b in data.get("content", []) if b.get("type") == "text")
    raw = raw.strip().lstrip("```json").lstrip("```").rstrip("```").strip()
    return json.loads(raw)


# ── Problem renderer ───────────────────────────────────────────────────────────
def render_problem(problem: dict, show_plots=True):
    # Header
    st.markdown(f"""
    <div class="problem-card">
        <h2 style="border:none;margin:0 0 8px 0;">{problem['title']}</h2>
        <p style="color:#5a4a3a;font-style:italic;margin:0 0 10px 0;">{problem['statement']}</p>
    </div>""", unsafe_allow_html=True)
    render_tags(problem.get("tags", []))
    st.markdown("<br>", unsafe_allow_html=True)

    # Metrics row
    m1, m2, m3 = st.columns(3)
    with m1:
        st.markdown(f"""<div class="metric-box">
            <div class="metric-label">Variable principal</div>
            <div class="metric-value" style="font-size:1.1rem">{problem.get('variables','—')}</div>
        </div>""", unsafe_allow_html=True)
    with m2:
        st.markdown(f"""<div class="metric-box">
            <div class="metric-label">Función objetivo</div>
            <div class="metric-value" style="font-size:1rem">{problem.get('objective','—')}</div>
        </div>""", unsafe_allow_html=True)
    with m3:
        st.markdown(f"""<div class="metric-box">
            <div class="metric-label">Restricción</div>
            <div class="metric-value" style="font-size:1rem">{problem.get('constraint','—')}</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    if show_plots and problem.get("plot_config"):
        tab1, tab2, tab3, tab4 = st.tabs([
            "📋 Solución paso a paso",
            "📈 Función objetivo",
            "📐 Diagrama geométrico",
            "🎬 Animación",
        ])
    else:
        tab1, = st.tabs(["📋 Solución paso a paso"])
        tab2 = tab3 = tab4 = None

    # ── Tab 1: Steps ──────────────────────────────────────────────────────────
    with tab1:
        st.markdown("### Desarrollo de la solución")
        render_steps_with_mathjax(
            problem.get("steps", []),
            problem.get("answer", ""),
        )

    # ── Tab 2: Plot ───────────────────────────────────────────────────────────
    if tab2 and problem.get("plot_config"):
        with tab2:
            st.markdown("### Gráfica de la función objetivo")
            try:
                fig = plot_objective(problem)
                st.pyplot(fig)
                plt.close(fig)
            except Exception as e:
                st.warning(f"No se pudo generar la gráfica: {e}")

    # ── Tab 3: Geometry ───────────────────────────────────────────────────────
    if tab3 and problem.get("geometry_type"):
        with tab3:
            st.markdown("### Diagrama del problema")
            try:
                fig = plot_geometry(problem)
                st.pyplot(fig)
                plt.close(fig)
            except Exception as e:
                st.warning(f"No se pudo generar el diagrama: {e}")

    # ── Tab 4: Animation ──────────────────────────────────────────────────────
    if tab4 and problem.get("plot_config"):
        with tab4:
            st.markdown("### Animación — descenso hacia el mínimo")
            with st.spinner("Generando animación…"):
                try:
                    b64 = animate_optimization(problem)
                    st.markdown(
                        f'<img src="data:image/gif;base64,{b64}" style="width:100%;border-radius:8px;">',
                        unsafe_allow_html=True,
                    )
                except Exception as e:
                    st.warning(f"No se pudo generar la animación: {e}")


# ══════════════════════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown('<div class="sidebar-title">OptimusCalc</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-sub">Cálculo de Optimización · Nivel Universitario</div>',
                unsafe_allow_html=True)
    st.markdown("---")

    mode = st.radio(
        "Modo",
        ["📚 Biblioteca de problemas", "🤖 Resolver con IA"],
        label_visibility="collapsed",
    )

    st.markdown("---")
    if mode == "📚 Biblioteca de problemas":
        categories = sorted({p["category"] for p in PROBLEMS})
        cat = st.selectbox("Categoría", ["Todas"] + categories)
        filtered = PROBLEMS if cat == "Todas" else [p for p in PROBLEMS if p["category"] == cat]
        titles = [p["title"] for p in filtered]
        sel_title = st.selectbox("Problema", titles)
        selected_problem = next(p for p in filtered if p["title"] == sel_title)

    st.markdown("---")
    st.markdown("""
    <div style="font-family:'IBM Plex Mono',monospace;font-size:0.65rem;color:#a09080;line-height:1.8">
    ∂ Derivadas · Criterio 1ª/2ª derivada<br>
    ∫ Restricciones de igualdad<br>
    ✓ Verificación de mínimo/máximo
    </div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("# ∂ OptimusCalc")
st.markdown("*Problemas de optimización con cálculo diferencial — explicados paso a paso*")
st.markdown("---")

if mode == "📚 Biblioteca de problemas":
    render_problem(selected_problem)

else:  # AI mode
    st.markdown("### 🤖 Ingresar nuevo problema")
    st.markdown("""
    <div class="problem-card" style="background:#fff8f0;border-top-color:#c8772a;">
    Describe el problema de optimización con todos sus datos. La IA lo resolverá paso a paso.
    </div>""", unsafe_allow_html=True)

    example = ("Un terreno rectangular debe tener un área de 260 m². "
                "El costo de la cerca del lado que da a la calle es $500/m (ladrillo, h=1.5m) "
                "y los otros tres lados cuestan $200/m (malla). "
                "¿Qué dimensiones minimizan el costo total?")

    user_input = st.text_area(
        "Enunciado del problema",
        value=example,
        height=160,
        placeholder="Escribe aquí el problema de optimización…",
    )

    if st.button("⟶  Resolver con IA", use_container_width=False):
        if user_input.strip():
            with st.spinner("Analizando y resolviendo el problema…"):
                try:
                    result = solve_with_ai(user_input)
                    st.session_state["ai_result"] = result
                except Exception as e:
                    st.error(f"Error al conectar con la IA: {e}")

    if "ai_result" in st.session_state:
        st.markdown("---")
        render_problem(st.session_state["ai_result"], show_plots=False)
        if st.button("🗑 Limpiar resultado"):
            del st.session_state["ai_result"]
