import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="Perfil de datos | LeanLab",
    page_icon="🔎",
    layout="wide",
)


st.title("🔎 Perfil de datos")

st.write(
    """
    Revisa la estructura, calidad y estadística descriptiva
    del archivo cargado.
    """
)


if "dataset" not in st.session_state:
    st.warning(
        """
        Todavía no hay información disponible. Primero carga un archivo
        desde la página Cargar datos.
        """
    )
    st.stop()


dataframe = st.session_state["dataset"]

nombre_archivo = st.session_state.get(
    "nombre_archivo",
    "Archivo sin nombre",
)

st.caption(
    f"Archivo activo: {nombre_archivo}"
)


total_filas = len(dataframe)
total_columnas = len(dataframe.columns)
total_nulos = int(dataframe.isna().sum().sum())
total_duplicados = int(dataframe.duplicated().sum())


columna_1, columna_2, columna_3, columna_4 = st.columns(4)

with columna_1:
    st.metric(
        label="Filas",
        value=f"{total_filas:,}",
    )

with columna_2:
    st.metric(
        label="Columnas",
        value=total_columnas,
    )

with columna_3:
    st.metric(
        label="Valores vacíos",
        value=f"{total_nulos:,}",
    )

with columna_4:
    st.metric(
        label="Duplicados",
        value=f"{total_duplicados:,}",
    )


st.divider()

st.markdown("## Calidad por columna")

perfil_columnas = pd.DataFrame(
    {
        "Columna": dataframe.columns,
        "Tipo": dataframe.dtypes.astype(str).values,
        "Registros": total_filas,
        "Valores vacíos": dataframe.isna().sum().values,
        "Porcentaje vacío": (
            dataframe.isna().mean().values * 100
        ).round(2),
        "Valores únicos": dataframe.nunique().values,
    }
)

st.dataframe(
    perfil_columnas,
    use_container_width=True,
    hide_index=True,
)


st.markdown("## Estadística descriptiva")

columnas_numericas = dataframe.select_dtypes(
    include="number"
).columns.tolist()


if columnas_numericas:
    estadistica = (
        dataframe[columnas_numericas]
        .describe()
        .transpose()
        .reset_index()
        .rename(
            columns={
                "index": "Variable",
                "count": "Cantidad",
                "mean": "Promedio",
                "std": "Desviación estándar",
                "min": "Mínimo",
                "25%": "Percentil 25",
                "50%": "Mediana",
                "75%": "Percentil 75",
                "max": "Máximo",
            }
        )
    )

    st.dataframe(
        estadistica,
        use_container_width=True,
        hide_index=True,
    )

else:
    st.info(
        "El archivo no contiene columnas numéricas."
    )


st.markdown("## Vista previa de los datos")

st.dataframe(
    dataframe.head(20),
    use_container_width=True,
)