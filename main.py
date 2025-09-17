import streamlit as st

# Configuración de la página
st.set_page_config(
    page_title="💜 BTS Universe",
    page_icon="💜",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personalizado para tema morado
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #e8d5ff 0%, #f0e6ff 100%);
    }
    .stTitle {
        color: #6a0dad !important;
        text-align: center;
        font-size: 3rem !important;
        text-shadow: 2px 2px 4px rgba(106, 13, 173, 0.3);
    }
    .stHeader {
        color: #8a2be2 !important;
        text-shadow: 1px 1px 2px rgba(138, 43, 226, 0.3);
    }
    .stSubheader {
        color: #9932cc !important;
    }
    div[data-testid="metric-container"] {
        background-color: rgba(147, 112, 219, 0.1);
        border: 1px solid #9370db;
        padding: 5% 5% 5% 10%;
        border-radius: 10px;
        box-shadow: 0 4px 8px rgba(147, 112, 219, 0.2);
    }
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #dda0dd 0%, #e6e6fa 100%);
    }
    .custom-container {
        background: rgba(147, 112, 219, 0.1);
        padding: 30px;
        border-radius: 20px;
        margin: 20px 0;
        border: 2px solid #ba55d3;
    }
    .purple-card {
        background: linear-gradient(145deg, #e8d5ff, #f0e6ff);
        padding: 20px;
        border-radius: 15px;
        border-left: 5px solid #8a2be2;
        margin: 15px 0;
        box-shadow: 0 4px 8px rgba(147, 112, 219, 0.3);
    }
</style>
""", unsafe_allow_html=True)

# Título principal
st.markdown("""
<div style='text-align: center; margin-bottom: 30px;'>
    <h1 style='color: #6a0dad; font-size: 4rem; margin-bottom: 10px; text-shadow: 3px 3px 6px rgba(106, 13, 173, 0.4);'>
        💜 BTS UNIVERSE 💜
    </h1>
    <h2 style='color: #8a2be2; font-size: 2rem; margin-bottom: 20px;'>
        방탄소년단 - Beyond The Scene
    </h2>
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    with st.container():
        st.image(
            "imagen/bts_logo.png",
            caption="Imagen representativa del grupo más exitoso de K-pop",
            use_container_width=True
        )
    
    st.markdown("</div>", unsafe_allow_html=True)


# Descripción del proyecto
st.markdown("""
<div class='custom-container'>
    <h2 style='color: #6a0dad; text-align: center; margin-bottom: 20px;'>✨ Sobre Este Proyecto</h2>
    <p style='font-size: 1.2rem; color: #6a0dad; line-height: 1.8; text-align: justify;'>
        Bienvenido a <strong>BTS Universe</strong>, una aplicación web interactiva dedicada a explorar 
        el increíble mundo de BTS (방탄소년단). Este proyecto presenta información completa sobre 
        el grupo de K-pop más influyente del siglo XXI, desde sus humildes comienzos en 2013 
        hasta convertirse en un fenómeno cultural global que ha roto barreras musicales, 
        lingüísticas y culturales.
    </p>
    <p style='font-size: 1.1rem; color: #8a2be2; line-height: 1.6; text-align: justify;'>
        A través de esta plataforma podrás conocer a los siete miembros que conforman BTS, 
        explorar su extensa discografía, y analizar datos fascinantes sobre su impacto 
        mundial. Prepárate para sumergirte en el universo púrpura de ARMY y descubrir 
        por qué BTS no es solo un grupo musical, sino un movimiento cultural.
    </p>
</div>
""", unsafe_allow_html=True)

# Información básica sobre BTS
st.markdown("## 🌟 Información Básica")

info_col1, info_col2 = st.columns(2)

with info_col1:
    st.markdown("""
    <div class='purple-card'>
        <h3 style='color: #6a0dad;'>🎯 Datos Principales</h3>
        <ul style='color: #6a0dad; font-size: 1.1rem;'>
            <li><strong>Debut:</strong> 13 de junio de 2013</li>
            <li><strong>Compañía:</strong> HYBE Corporation</li>
            <li><strong>Géneros:</strong> K-pop, Hip-hop, R&B, EDM</li>
            <li><strong>Miembros:</strong> 7 integrantes</li>
            <li><strong>Fandom:</strong> ARMY</li>
            <li><strong>Colores:</strong> Púrpura y Plateado</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with info_col2:
    st.markdown("""
    <div class='purple-card'>
        <h3 style='color: #6a0dad;'>🏆 Logros Históricos</h3>
        <ul style='color: #6a0dad; font-size: 1.1rem;'>
            <li>Primer grupo de K-pop #1 en Billboard Hot 100</li>
            <li>6 álbumes #1 en Billboard 200</li>
            <li>Múltiples nominaciones Grammy</li>
            <li>Embajadores de UNICEF</li>
            <li>Discurso en la ONU (3 veces)</li>
            <li>Orden del Mérito Cultural de Corea</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# Métricas de impacto
st.markdown("## 📈 Impacto Global de BTS")

metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)

with metric_col1:
    st.metric(
        label="🏆 Álbumes #1 Billboard",
        value="6",
        delta="+3 desde 2020"
    )

with metric_col2:
    st.metric(
        label="🌍 Seguidores Instagram", 
        value="75M+",
        delta="+10M este año"
    )

with metric_col3:
    st.metric(
        label="📱 Views 'Dynamite'",
        value="1.7B+",
        delta="YouTube"
    )

with metric_col4:
    st.metric(
        label="🎖️ Premios Totales",
        value="500+",
        delta="Internacionales"
    )

# Significado y filosofía
st.markdown("""
<div class='custom-container'>
    <h2 style='color: #6a0dad; text-align: center;'>💭 Filosofía BTS</h2>
    <div style='display: flex; justify-content: space-around; flex-wrap: wrap;'>
        <div style='flex: 1; min-width: 250px; margin: 10px; padding: 20px; background: rgba(186, 85, 211, 0.1); border-radius: 15px;'>
            <h4 style='color: #8a2be2; text-align: center;'>🛡️ Bulletproof</h4>
            <p style='color: #6a0dad; text-align: center;'>Resistir las críticas y presiones de la sociedad</p>
        </div>
        <div style='flex: 1; min-width: 250px; margin: 10px; padding: 20px; background: rgba(186, 85, 211, 0.1); border-radius: 15px;'>
            <h4 style='color: #8a2be2; text-align: center;'>🌅 Beyond The Scene</h4>
            <p style='color: #6a0dad; text-align: center;'>Ir más allá de las expectativas y límites</p>
        </div>
        <div style='flex: 1; min-width: 250px; margin: 10px; padding: 20px; background: rgba(186, 85, 211, 0.1); border-radius: 15px;'>
            <h4 style='color: #8a2be2; text-align: center;'>💜 Love Yourself</h4>
            <p style='color: #6a0dad; text-align: center;'>Mensaje de autoamor y aceptación personal</p>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Call to action
st.markdown("""
<div style='text-align: center; margin: 40px 0;'>
    <h2 style='color: #6a0dad;'>🚀 Explora el Universo BTS</h2>
    <p style='font-size: 1.2rem; color: #8a2be2;'>
        Navega por las diferentes páginas para descubrir más sobre los miembros, 
        su música y datos fascinantes. ¡La aventura púrpura apenas comienza!
    </p>
</div>
""", unsafe_allow_html=True)

# Footer
st.markdown("""
<div style='text-align: center; margin-top: 50px; padding: 20px; background: rgba(147, 112, 219, 0.1); border-radius: 15px;'>
    <p style='color: #8a2be2; font-style: italic;'>
        "여러분이 있어 더 단단해진 우리를 보여드릴게요" - BTS<br>
        <em>"Les mostraremos que nos hemos vuelto más fuertes porque ustedes están aquí"</em>
    </p>
</div>
""", unsafe_allow_html=True)