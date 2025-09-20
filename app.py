import streamlit as st

# Configuración inicial
st.set_page_config(
    page_title="Mi Portafolio",
    page_icon=":tada:",
    layout="wide"
)

# Menú lateral
options = ["Inicio", "Proyectos", "Sobre mí", "Contacto"]
menu = st.sidebar.radio("Menú", options, index=0)

# Secciones
if menu == "Inicio":
    col1, col2 = st.columns([1, 3])

    with col1:
        st.image("assets/perfil.jpg", width=180)
    with col2: 
        st.markdown("""
            👋 Hola, soy **Alejandro**
            ### Analista de Datos | Científico de Datos
            Transformo datos en **decisiones inteligentes**.
            """)
    
    st.write("---")

    st.markdown("### ⭐ Mis Highlights")
    col1, col2, col3 = st.columns(3)
    col1.metric("📂 Proyectos", "50+")
    col2.metric("📜 Certificaciones", "30+")
    col3.metric("💻 Experiencia en datos", "1+ años")

    st.write("---")

    # Redes sociales
    st.markdown("### 🌐 Encuéntrame en:")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown('[🔗 LinkedIn](https://www.linkedin.com/in/alejandro-lopez-python)', unsafe_allow_html=True)
    with col2:
        st.markdown('[🐱 GitHub](https://github.com/Alejandro-lopez1)', unsafe_allow_html=True)
    with col3:
        st.markdown('[✉️ Gmail](mailto:alejandro.lopez14591@gmail.com)', unsafe_allow_html=True)

elif menu == "Proyectos":
    st.title("📂 Mis Proyectos más Recientes")

    # Proyecto 1
    st.markdown("### Expectativas de Inflación a 12 Meses en Argentina")
    st.markdown("Análisis de las expectativas inflacionarias utilizando series de tiempo y visualizaciones para entender la tendencia de precios a un año.")
    st.image("assets/inflacion.png", caption="Vista previa", use_container_width=True)
    st.markdown("[Ver en GitHub](https://github.com/Alejandro-lopez1/expectativas-inflacion)")

     # Proyecto 2
    st.markdown("### Análisis de Rentabilidad de Tiendas (Sucursal)")
    st.markdown("Estudio de la rentabilidad por sucursal, identificando las más y menos eficientes mediante dashboards interactivos y análisis estadístico.")
    st.image("assets/tiendas.png", caption="Vista previa", use_container_width=True)
    st.markdown("[Ver en GitHub](https://github.com/Alejandro-lopez1/challenge-AluraStorelatam)")

    # Proyecto 3
    st.markdown("### Análisis y Predicción de Cancelación de Clientes")
    st.markdown("Predicción de churn de clientes usando modelos de machine learning, con el objetivo de reducir la pérdida de usuarios y aumentar la retención.")
    st.image("assets/churn.png", caption="Vista previa", use_container_width=True)
    st.markdown("[Ver en GitHub](https://github.com/Alejandro-lopez1/telecom-analisis-evasion-de-clientes-parte-2)")

    # Proyecto 4
    st.markdown("### Dolar Blue Tracker")
    st.markdown("Aplicación para seguir la cotización del dólar blue en tiempo real, con gráficos históricos y alertas de variaciones importantes.")
    st.image("assets/dolar.png", caption="Vista previa", use_container_width=True)
    st.markdown("[Ver en GitHub](https://github.com/Alejandro-lopez1/dolar-blue-tracer)")

elif menu == "Sobre mí":
    st.title("🙋 Sobre mí")

    # Presentación principal
    st.markdown("""
    👋 Hola, soy **Alejandro**  
    Analista de Datos | Científico de Datos  
    Transformo datos en **decisiones inteligentes** y me apasiona convertir información en valor para la toma de decisiones.
    """)

    st.write("---")  # separador visual

    # Habilidades como tarjetas
    st.markdown("### 🛠 Habilidades principales")
    habilidades = [
        ("🐍 Python", "numpy, pandas, matplotlib, seaborn, scikit-learn, Streamlit, plotly, sqlalchemy"),
        ("💾 SQL", "MySQL, PostgreSQL"),
        ("📊 Excel", "Google Sheets, LibreOffice Calc"),
        ("📈 Power BI", "Metabase"),
        ("📐 Análisis estadístico", ""),
        ("📊 Visualización de datos", ""),
        ("🤖 Machine Learning básico", ""),
        ("🧹 Limpieza y transformación de datos", ""),
        ("💬 Comunicación efectiva", ""),
        ("🧰 Git y GitHub", ""),
        ("🤝 Trabajo en equipo", "")
    ]

    # Mostrar en columnas de 3
    cols = st.columns(3)
    for i, (titulo, desc) in enumerate(habilidades):
        with cols[i % 3]:
            st.markdown(f"""
            <div style="
                background-color: #ddeeff; 
                color: #111111;
                padding: 12px; 
                margin-bottom: 8px; 
                border-radius: 10px;
                box-shadow: 2px 2px 5px rgba(0,0,0,0.1);
            ">
                <strong>{titulo}</strong><br>
                <small>{desc}</small>
            </div>
            """, unsafe_allow_html=True)

    st.write("---")  # separador visual

    # Bloque de motivación / resumen
    st.markdown("""
    💡 **Mi enfoque:** Aprender constantemente, enfrentar nuevos desafíos y encontrar la manera más óptima de resolver problemas en diferentes entornos de trabajo (Windows - Linux).
    """)



elif menu == "Contacto":
    st.title("📬 Contacto")
    st.info("Puedes dejarme un mensaje y me pondré en contacto contigo.")
    with st.form("contact_form"):
        name = st.text_input("Tu nombre")
        email = st.text_input("Tu email")
        message = st.text_area("Mensaje")
        submitted = st.form_submit_button("Enviar")
        if submitted:
            st.success("¡Gracias por tu mensaje! Me pondré en contacto pronto.")
