import streamlit as st
import random
import time
import pandas as pd
import os

st.set_page_config(page_title="Experimento de decisión", layout="centered")

# CONFIGURACIÓN DEL EXPERIMENTO
MAX_DECISIONS = 20
PUNTOS_A = 1
PUNTOS_B = 15
PROB_CASTIGO = 0.31
CASTIGOS_POSIBLES = [-5, -10, -15]

ARCHIVO_RESULTADOS = "resultados_experimento.xlsx"

# Estado del jugador
if "points" not in st.session_state:
    st.session_state.points = 0

if "decisions" not in st.session_state:
    st.session_state.decisions = 0

if "risk_count" not in st.session_state:
    st.session_state.risk_count = 0

if "safe_count" not in st.session_state:
    st.session_state.safe_count = 0

if "guardado" not in st.session_state:
    st.session_state.guardado = False

st.title("Experimento de decisión")

name = st.text_input("Nombre o alias")

st.write("### Preguntas iniciales")

impulsividad = st.slider(
    "1. Me gusta asumir riesgos y actuar impulsivamente",
    1,10,5)

emociones = st.slider(
    "2. Disfruto buscando emociones fuertes o situaciones excitantes",
    1,10,5)

aburrimiento = st.slider(
    "3. Me aburro fácilmente cuando las cosas son demasiado tranquilas",
    1,10,5)

st.write("---")

st.write("Decisiones restantes:", MAX_DECISIONS - st.session_state.decisions)
st.write("Puntos actuales:", st.session_state.points)

st.write("Veces que elegiste A:", st.session_state.safe_count)
st.write("Veces que elegiste B:", st.session_state.risk_count)

if st.session_state.decisions < MAX_DECISIONS:

    col1, col2 = st.columns(2)

    with col1:
        if st.button("🟢 Botón A (+1 seguro)"):

            st.session_state.points += PUNTOS_A
            st.session_state.decisions += 1
            st.session_state.safe_count += 1

            st.success("Ganaste 1 punto")

    with col2:
        if st.button("🔴 Botón B (+15 / riesgo)"):

            st.session_state.decisions += 1
            st.session_state.risk_count += 1

            if random.random() < PROB_CASTIGO:

                castigo = random.choice(CASTIGOS_POSIBLES)
                st.session_state.points += castigo
                st.error(f"⚠️ CASTIGO: {castigo} puntos")

            else:

                st.session_state.points += PUNTOS_B
                st.success("Ganaste 15 puntos")

else:

    st.subheader("Experimento terminado")
    st.write("Puntuación final:", st.session_state.points)

    st.write("---")

    st.write("### Tu perfil de riesgo")

    if st.session_state.risk_count <= 3:
        perfil = "Perfil conservador"
    elif st.session_state.risk_count <= 7:
        perfil = "Perfil intermedio"
    else:
        perfil = "Alta persistencia en el riesgo"

    st.write(perfil)

    st.write("Veces que pulsaste B:", st.session_state.risk_count)

    st.write("### Ranking de persistencia en el riesgo")

    porcentaje_riesgo = st.session_state.risk_count / MAX_DECISIONS
    st.progress(porcentaje_riesgo)

    # GUARDAR RESULTADOS SOLO UNA VEZ
    if not st.session_state.guardado and name != "":

        nuevo_registro = pd.DataFrame([{
            "Nombre": name,
            "Puntos": st.session_state.points,
            "Decisiones_A": st.session_state.safe_count,
            "Decisiones_B": st.session_state.risk_count,
            "Impulsividad": impulsividad,
            "Busqueda_emociones": emociones,
            "Aburrimiento": aburrimiento
        }])

        if os.path.exists(ARCHIVO_RESULTADOS):

            df_existente = pd.read_excel(ARCHIVO_RESULTADOS)
            df_total = pd.concat([df_existente, nuevo_registro], ignore_index=True)

        else:

            df_total = nuevo_registro

        df_total.to_excel(ARCHIVO_RESULTADOS, index=False)

        st.session_state.guardado = True

        st.success("Resultado guardado correctamente")

st.write("---")
st.caption("Tienes un número limitado de decisiones. Elige bien.")
