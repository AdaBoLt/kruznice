import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
from fpdf import FPDF

# --- HLAVNÝ PANEL ---
st.title("Body na kružnici")
st.write("Webová aplikace pro vykreslení bodů na kružnici.")

# --- VSTUPNÉ PARAMETRY ---
st.sidebar.header("Parametry kružnice")
x0 = st.sidebar.number_input("Střed - x", value=0.0)
y0 = st.sidebar.number_input("Střed - y", value=0.0)
r = st.sidebar.number_input("Poloměr (m)", value=5.0, min_value=0.1)
n = st.sidebar.slider("Počet bodů", min_value=1, max_value=50, value=8)
color = st.sidebar.color_picker("Barva bodů", "#ff0000")

# --- VÝPOČET BODŮ ---
angles = np.linspace(0, 2*np.pi, n, endpoint=False)
x_points = x0 + r * np.cos(angles)
y_points = y0 + r * np.sin(angles)

# --- GRAF ---
fig, ax = plt.subplots()
circle = plt.Circle((x0, y0), r, fill=False, linestyle="--", color="blue")
ax.add_patch(circle)
ax.scatter(x_points, y_points, c=color, label="Body na kružnici")

# osy
ax.axhline(0, color="black", linewidth=0.5)
ax.axvline(0, color="black", linewidth=0.5)
ax.set_aspect("equal", adjustable="box")
ax.set_xlabel("x [m]")
ax.set_ylabel("y [m]")
ax.legend()
st.pyplot(fig)

# --- INFORMACE O AUTOROVI ---
st.sidebar.subheader("O aplikaci")
st.sidebar.write("Autor: Adam Pevný")
st.sidebar.write("Kontakt: adam.pevny@email.com")
st.sidebar.write("Technologie: Python, Streamlit, Matplotlib, FPDF")

# --- EXPORT DO PDF ---
def save_pdf():
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt="Body na kruznici", ln=True, align="C")

    pdf.ln(10)
    pdf.multi_cell(0, 10, txt=f"Střed: ({x0}, {y0})\nPoloměr: {r} m\nPočet bodů: {n}\nBarva: {color}\n")
    pdf.multi_cell(0, 10, txt="Autor: Adam Pevný\nKontakt: adam.pevny@email.com")

    # uloženie obrázka
    fig.savefig("circle.png")
    pdf.image("circle.png", x=10, y=80, w=150)

    pdf.output("vystup.pdf")

if st.button("Export do PDF"):
    save_pdf()
    st.success("PDF bylo vytvořeno (soubor vystup.pdf).")
