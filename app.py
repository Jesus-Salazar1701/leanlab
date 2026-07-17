import streamlit as st


st.set_page_config(
    page_title="LeanLab",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)


st.title("📊 LeanLab")

st.subheader(
    "Plataforma digital de análisis y mejora continua"
)

st.write(
    """
    LeanLab integra herramientas Lean Six Sigma para analizar datos,
    identificar causas, evaluar la capacidad de los procesos y dar
    seguimiento a iniciativas de mejora.
    """
)

st.divider()

st.markdown("## Módulos de la plataforma")

columna_1, columna_2, columna_3 = st.columns(3)

with columna_1:
    st.markdown("### 📁 Datos")
    st.write(
        """
        Carga archivos Excel o CSV y revisa la calidad de la información.
        """
    )

with columna_2:
    st.markdown("### 📊 Analizar")
    st.write(
        """
        Genera análisis descriptivos, diagramas de Pareto y estudios
        estadísticos.
        """
    )

with columna_3:
    st.markdown("### 📈 Controlar")
    st.write(
        """
        Evalúa capacidad de proceso y desarrolla cartas de control.
        """
    )

st.divider()

st.markdown("## Estado del proyecto")

indicador_1, indicador_2, indicador_3, indicador_4 = st.columns(4)

with indicador_1:
    st.metric(
        label="Archivos cargados",
        value="0",
    )

with indicador_2:
    st.metric(
        label="Análisis realizados",
        value="0",
    )

with indicador_3:
    st.metric(
        label="Proyectos activos",
        value="0",
    )

with indicador_4:
    st.metric(
        label="Acciones abiertas",
        value="0",
    )

st.info(
    "Utiliza el menú lateral para comenzar cargando un archivo."
)