from pathlib import Path

import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="Cargar datos | LeanLab",
    page_icon="📁",
    layout="wide",
)


st.title("📁 Cargar datos")

st.write(
    """
    Importa un archivo CSV o Excel para comenzar el análisis.
    El archivo se utilizará temporalmente durante la sesión.
    """
)

archivo = st.file_uploader(
    label="Selecciona un archivo",
    type=["csv", "xlsx"],
    help="Formatos permitidos: CSV y Excel XLSX.",
)


if archivo is None:
    st.info(
        "Selecciona un archivo para visualizar su contenido."
    )
    st.stop()


try:
    extension = Path(archivo.name).suffix.lower()

    if extension == ".csv":
        dataframe = pd.read_csv(archivo)

    elif extension == ".xlsx":
        dataframe = pd.read_excel(archivo)

    else:
        st.error("El formato del archivo no está permitido.")
        st.stop()


    if dataframe.empty:
        st.warning(
            "El archivo fue leído, pero no contiene registros."
        )
        st.stop()


    st.session_state["dataset"] = dataframe
    st.session_state["nombre_archivo"] = archivo.name


    st.success(
        f"Archivo cargado correctamente: {archivo.name}"
    )


    total_registros = len(dataframe)
    total_columnas = len(dataframe.columns)
    total_nulos = int(dataframe.isna().sum().sum())
    total_duplicados = int(dataframe.duplicated().sum())


    columna_1, columna_2, columna_3, columna_4 = st.columns(4)

    with columna_1:
        st.metric(
            label="Registros",
            value=f"{total_registros:,}",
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
            label="Registros duplicados",
            value=f"{total_duplicados:,}",
        )


    st.divider()

    st.markdown("## Vista previa")

    st.dataframe(
        dataframe.head(20),
        use_container_width=True,
    )


    st.markdown("## Información de las columnas")

    resumen_columnas = pd.DataFrame(
        {
            "Columna": dataframe.columns,
            "Tipo de dato": dataframe.dtypes.astype(str).values,
            "Valores vacíos": dataframe.isna().sum().values,
            "Valores únicos": dataframe.nunique().values,
        }
    )

    st.dataframe(
        resumen_columnas,
        use_container_width=True,
        hide_index=True,
    )


except UnicodeDecodeError:
    st.error(
        """
        No fue posible leer el archivo CSV. Es posible que utilice una
        codificación diferente.
        """
    )

except Exception as error:
    st.error(
        f"No fue posible procesar el archivo: {error}"
    )