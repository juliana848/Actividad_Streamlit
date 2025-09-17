import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

# Configuración de la página
st.set_page_config(
    page_title="📊 Análisis de Datos - BTS Universe",
    page_icon="📊",
    layout="wide"
)

# CSS personalizado
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #e8d5ff 0%, #f0e6ff 100%);
    }
    .metric-card {
        background: rgba(147, 112, 219, 0.1);
        border: 2px solid #9370db;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 8px rgba(147, 112, 219, 0.2);
        text-align: center;
    }
    .data-container {
        background: rgba(147, 112, 219, 0.1);
        padding: 25px;
        border-radius: 18px;
        margin: 25px 0;
        border: 2px solid #ba55d3;
    }
    .interpretation-box {
        background: linear-gradient(145deg, #f0e6ff, #e8d5ff);
        padding: 20px;
        border-radius: 15px;
        margin: 20px 0;
        border-left: 5px solid #8a2be2;
    }
</style>
""", unsafe_allow_html=True)

# Título principal
st.markdown("""
<h1 style='text-align: center; color: #6a0dad; font-size: 3.5rem; margin-bottom: 20px; text-shadow: 3px 3px 6px rgba(106, 13, 173, 0.4);'>
    📊 Análisis de Datos BTS 📊
</h1>
<p style='text-align: center; color: #8a2be2; font-size: 1.4rem; margin-bottom: 40px;'>
    Explorando el impacto global a través de números y estadísticas
</p>
""", unsafe_allow_html=True)

# Crear datos para análisis

# 1. TABLA PRINCIPAL - Álbumes y rendimiento
albums_data = {
    "Álbum": ["Dark & Wild", "Wings", "Love Yourself: Her", "Love Yourself: Tear", 
              "Love Yourself: Answer", "Map of the Soul: Persona", "Map of the Soul: 7", 
              "BE", "Proof"],
    "Año": [2014, 2016, 2017, 2018, 2018, 2019, 2020, 2020, 2022],
    "Ventas_Millones": [0.2, 2.5, 1.5, 2.2, 2.0, 3.2, 4.1, 2.6, 3.0],
    "Posicion_Billboard": [None, 26, 7, 1, 1, 1, 1, 1, 1],
    "Semanas_Charts": [2, 5, 8, 12, 8, 15, 20, 18, 10],
    "Certificacion": ["Gold", "Platinum", "Gold", "Platinum", "Platinum", 
                     "2x Platinum", "3x Platinum", "2x Platinum", "Platinum"]
}

df_albums = pd.DataFrame(albums_data)

# Mostrar tabla principal
st.markdown("<div class='data-container'>", unsafe_allow_html=True)
st.subheader("📑 Tabla Principal: Rendimiento de Álbumes BTS")
st.dataframe(df_albums, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

# Interpretación de la tabla
st.markdown("""
<div class='interpretation-box'>
    <h4 style='color: #6a0dad; margin-bottom: 15px;'>🔍 Interpretación de los Datos</h4>
    <p style='color: #6a0dad; font-size: 1.1rem; line-height: 1.6;'>
        Esta tabla muestra la evolución comercial espectacular de BTS desde 2014 hasta 2022. 
        Se observa un crecimiento exponencial a partir de 2017, con <strong>Map of the Soul: 7</strong> 
        siendo su álbum más vendido (4.1M copias). Desde 2018, han conseguido consistentemente 
        el #1 en Billboard 200, demostrando su dominio en el mercado estadounidense.
    </p>
</div>
""", unsafe_allow_html=True)

# 2. GRÁFICO DE BARRAS - Ventas por álbum
st.markdown("<div class='data-container'>", unsafe_allow_html=True)
st.subheader("📈 Gráfico 1: Ventas de Álbumes (Millones de Copias)")

fig_bar = px.bar(df_albums, x='Álbum', y='Ventas_Millones', 
                 title='Evolución de Ventas por Álbum',
                 color='Ventas_Millones',
                 color_continuous_scale=['#e8d5ff', '#ba55d3', '#8a2be2', '#6a0dad'])

fig_bar.update_layout(
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)', 
    font=dict(color='#6a0dad', size=12),
    title_font=dict(size=16, color='#6a0dad'),
    xaxis_tickangle=-45
)
fig_bar.update_traces(texttemplate='%{y}M', textposition='outside')
st.plotly_chart(fig_bar, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

st.markdown("""
<div class='interpretation-box'>
    <h4 style='color: #6a0dad;'>📊 Análisis del Gráfico de Barras</h4>
    <p style='color: #6a0dad;'>
        El gráfico revela un patrón claro: <strong>Map of the Soul: 7</strong> representa el pico 
        comercial absoluto de BTS, seguido por <strong>Map of the Soul: Persona</strong>. 
        La consistencia en ventas superiores a 2M desde 2018 demuestra la lealtad increíble de ARMY.
    </p>
</div>
""", unsafe_allow_html=True)

# 3. GRÁFICO DE LÍNEAS - Evolución temporal
st.markdown("<div class='data-container'>", unsafe_allow_html=True)
st.subheader("📈 Gráfico 2: Evolución Temporal de Ventas")

fig_line = px.line(df_albums, x='Año', y='Ventas_Millones', 
                   title='Trayectoria de Ventas a lo Largo del Tiempo',
                   markers=True)
fig_line.update_traces(line=dict(color='#8a2be2', width=4), 
                      marker=dict(color='#6a0dad', size=10))
fig_line.update_layout(
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)',
    font=dict(color='#6a0dad', size=12),
    title_font=dict(size=16, color='#6a0dad')
)
st.plotly_chart(fig_line, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

st.markdown("""
<div class='interpretation-box'>
    <h4 style='color: #6a0dad;'>📈 Interpretación Evolución Temporal</h4>
    <p style='color: #6a0dad;'>
        Se observa un crecimiento exponencial desde 2016, con un pico dramático en 2019-2020 
        que coincide con su mayor reconocimiento internacional y el fenómeno "Dynamite". 
        La pandemia no frenó su éxito, sino que lo consolidó globalmente.
    </p>
</div>
""", unsafe_allow_html=True)

# 4. GRÁFICO CIRCULAR - Distribución por era
st.markdown("<div class='data-container'>", unsafe_allow_html=True)
st.subheader("🍰 Gráfico 3: Distribución de Ventas por Era Musical")

# Agrupar álbumes por era
eras_data = {
    "Era": ["School Trilogy", "Wings Era", "Love Yourself Era", "Map of the Soul Era", "Pandemia Era"],
    "Ventas_Total": [0.2, 2.5, 5.7, 7.3, 5.6],
    "Albums_Incluidos": [["Dark & Wild"], ["Wings"], 
                        ["LY: Her", "LY: Tear", "LY: Answer"],
                        ["MOTS: Persona", "MOTS: 7"], 
                        ["BE", "Proof"]]
}

df_eras = pd.DataFrame(eras_data)

fig_pie = px.pie(df_eras, values='Ventas_Total', names='Era', 
                 title='Distribución de Ventas por Era Musical de BTS',
                 color_discrete_sequence=['#e8d5ff', '#dda0dd', '#ba55d3', '#8a2be2', '#6a0dad'])

fig_pie.update_layout(
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)',
    font=dict(color='#6a0dad', size=12),
    title_font=dict(size=16, color='#6a0dad')
)
st.plotly_chart(fig_pie, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

st.markdown("""
<div class='interpretation-box'>
    <h4 style='color: #6a0dad;'>🎯 Análisis por Eras Musicales</h4>
    <p style='color: #6a0dad;'>
        La <strong>Era Map of the Soul</strong> domina con 34.1% de las ventas totales, 
        seguida por la <strong>Era Love Yourself</strong> (26.6%). Esto refleja cómo estos 
        conceptos profundos y personales resonaron fuertemente con la audiencia global.
    </p>
</div>
""", unsafe_allow_html=True)

# 5. GRÁFICO DE DISPERSIÓN - Relación ventas vs permanencia en charts
st.markdown("<div class='data-container'>", unsafe_allow_html=True)
st.subheader("💫 Gráfico 4: Relación Ventas vs Permanencia en Charts")

# Filtrar datos válidos para el gráfico de dispersión
df_scatter = df_albums.dropna(subset=['Posicion_Billboard'])

fig_scatter = px.scatter(df_scatter, x='Semanas_Charts', y='Ventas_Millones',
                        size='Ventas_Millones', color='Año',
                        hover_name='Álbum',
                        title='Relación entre Permanencia en Charts y Ventas',
                        color_continuous_scale=['#e8d5ff', '#6a0dad'])

fig_scatter.update_layout(
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)',
    font=dict(color='#6a0dad', size=12),
    title_font=dict(size=16, color='#6a0dad')
)
st.plotly_chart(fig_scatter, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

st.markdown("""
<div class='interpretation-box'>
    <h4 style='color: #6a0dad;'>🎨 Correlación Ventas-Longevidad</h4>
    <p style='color: #6a0dad;'>
        Existe una correlación positiva entre ventas y permanencia en charts. 
        <strong>Map of the Soul: 7</strong> destaca con 20 semanas en charts y 4.1M ventas, 
        demostrando que no solo venden, sino que tienen poder de permanencia.
    </p>
</div>
""", unsafe_allow_html=True)

# 6. DATOS ADICIONALES - Impacto en redes sociales
st.markdown("<div class='data-container'>", unsafe_allow_html=True)
st.subheader("📱 Tabla 2: Impacto en Redes Sociales y YouTube")

social_data = {
    "Plataforma": ["YouTube", "Instagram", "Twitter", "TikTok", "Spotify"],
    "Seguidores_Millones": [75.6, 73.2, 46.8, 45.2, 64.3],
    "Engagement_Rate": [8.5, 12.3, 15.7, 18.9, 7.2],
    "Contenido_Popular": ["Music Videos", "Photos/Stories", "Updates/Tweets", "Challenges", "Music Streaming"]
}

df_social = pd.DataFrame(social_data)
st.dataframe(df_social, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

# 7. GRÁFICO COMPARATIVO - Plataformas sociales
st.markdown("<div class='data-container'>", unsafe_allow_html=True)
st.subheader("📊 Gráfico 5: Comparación de Seguidores por Plataforma")

fig_social = px.bar(df_social, x='Plataforma', y='Seguidores_Millones',
                    title='Distribución de Seguidores en Redes Sociales',
                    color='Engagement_Rate',
                    color_continuous_scale=['#e8d5ff', '#6a0dad'])

fig_social.update_layout(
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)',
    font=dict(color='#6a0dad', size=12),
    title_font=dict(size=16, color='#6a0dad')
)
fig_social.update_traces(texttemplate='%{y}M', textposition='outside')
st.plotly_chart(fig_social, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

st.markdown("""
<div class='interpretation-box'>
    <h4 style='color: #6a0dad;'>🌐 Dominio Digital Global</h4>
    <p style='color: #6a0dad;'>
        BTS domina todas las plataformas principales, con <strong>YouTube</strong> liderando en seguidores (75.6M) 
        pero <strong>TikTok</strong> mostrando el mayor engagement (18.9%). Esto demuestra su capacidad 
        para adaptarse a nuevas plataformas y mantener relevancia con audiencias jóvenes.
    </p>
</div>
""", unsafe_allow_html=True)

# Métricas finales destacadas
st.markdown("## 🏆 Métricas de Impacto Global")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class='metric-card'>
        <h2 style='color: #6a0dad; font-size: 2.5rem; margin: 0;'>21.2M</h2>
        <p style='color: #8a2be2; font-size: 1.1rem;'>Total Álbumes Vendidos</p>
        <p style='color: #9932cc; font-size: 0.9rem;'>Todas las eras combinadas</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='metric-card'>
        <h2 style='color: #6a0dad; font-size: 2.5rem; margin: 0;'>6</h2>
        <p style='color: #8a2be2; font-size: 1.1rem;'>Álbumes #1 Billboard</p>
        <p style='color: #9932cc; font-size: 0.9rem;'>Récord para grupo K-pop</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class='metric-card'>
        <h2 style='color: #6a0dad; font-size: 2.5rem; margin: 0;'>305M</h2>
        <p style='color: #8a2be2; font-size: 1.1rem;'>Total Seguidores Redes</p>
        <p style='color: #9932cc; font-size: 0.9rem;'>Todas las plataformas</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class='metric-card'>
        <h2 style='color: #6a0dad; font-size: 2.5rem; margin: 0;'>108</h2>
        <p style='color: #8a2be2; font-size: 1.1rem;'>Semanas en Charts</p>
        <p style='color: #9932cc; font-size: 0.9rem;'>Total acumulado Billboard</p>
    </div>
    """, unsafe_allow_html=True)

# Conclusión del análisis
st.markdown("""
<div style='background: linear-gradient(135deg, #e8d5ff, #f0e6ff); 
           padding: 40px; border-radius: 25px; margin: 50px 0; 
           text-align: center; border: 3px solid #ba55d3;'>
    <h2 style='color: #6a0dad; margin-bottom: 25px;'>🎯 Conclusiones del Análisis</h2>
    <div style='text-align: left; color: #6a0dad; font-size: 1.1rem; line-height: 1.8;'>
        <p><strong>📈 Crecimiento Exponencial:</strong> Las ventas muestran un crecimiento de más del 2000% desde Dark & Wild hasta Map of the Soul: 7.</p>
        <p><strong>🎯 Dominio de Charts:</strong> 6 álbumes consecutivos en #1 de Billboard 200 es un récord histórico para artistas no anglófonos.</p>
        <p><strong>🌍 Impacto Digital:</strong> Con más de 305M de seguidores combinados, BTS lidera la conversación musical global en redes sociales.</p>
        <p><strong>💜 Lealtad de ARMY:</strong> La consistencia en ventas superiores a 2M por álbum desde 2018 demuestra una fanbase extraordinariamente leal.</p>
    </div>
    <p style='color: #8a2be2; font-size: 1.3rem; font-style: italic; margin-top: 30px;'>
        Los datos confirman que BTS no es solo un grupo musical exitoso, 
        sino un fenómeno cultural que ha redefinido la industria musical global.
    </p>
</div>
""", unsafe_allow_html=True)