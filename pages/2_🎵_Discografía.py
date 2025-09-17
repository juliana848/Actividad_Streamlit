import streamlit as st

# Configuración de la página
st.set_page_config(
    page_title="🎵 Discografía - BTS Universe",
    page_icon="🎵",
    layout="wide"
)

# CSS personalizado
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #e8d5ff 0%, #f0e6ff 100%);
    }
    .album-card {
        background: linear-gradient(145deg, #f0e6ff, #e8d5ff);
        padding: 25px;
        border-radius: 18px;
        margin: 20px 0;
        border: 2px solid #ba55d3;
        box-shadow: 0 8px 16px rgba(147, 112, 219, 0.3);
        transition: transform 0.3s ease;
    }
    .album-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 12px 24px rgba(147, 112, 219, 0.4);
    }
    .era-section {
        background: rgba(147, 112, 219, 0.1);
        padding: 30px;
        border-radius: 20px;
        margin: 30px 0;
        border-left: 8px solid #8a2be2;
    }
    .song-list {
        background: rgba(186, 85, 211, 0.1);
        padding: 20px;
        border-radius: 15px;
        margin: 15px 0;
    }
    .menu-container {
        background: rgba(147, 112, 219, 0.15);
        padding: 25px;
        border-radius: 18px;
        margin: 25px 0;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Título principal
st.markdown("""
<h1 style='text-align: center; color: #6a0dad; font-size: 3.5rem; margin-bottom: 20px; text-shadow: 3px 3px 6px rgba(106, 13, 173, 0.4);'>
    🎵 Discografía de BTS 🎵
</h1>
<p style='text-align: center; color: #8a2be2; font-size: 1.4rem; margin-bottom: 30px;'>
    Un viaje musical a través de una década de éxitos
</p>
""", unsafe_allow_html=True)

# Menú interno para navegación
st.markdown("""
<div class='menu-container'>
    <h3 style='color: #6a0dad; margin-bottom: 20px;'>🎼 Explora la Música de BTS</h3>
    <p style='color: #8a2be2; font-size: 1.1rem;'>Desde sus humildes comienzos hasta los éxitos mundiales</p>
</div>
""", unsafe_allow_html=True)

disco_menu = st.selectbox(
    "Selecciona una categoría para explorar:", 
    ["🏆 Álbumes de Estudio", "🤝 Colaboraciones Especiales", "📈 Hits Principales"],
    key="disco_selector"
)

if disco_menu == "🏆 Álbumes de Estudio":
    st.markdown("""
    <h2 style='color: #6a0dad; text-align: center; margin: 30px 0;'>🏆 Álbumes de Estudio Oficiales</h2>
    """, unsafe_allow_html=True)
    
    albums = [
        {
            "titulo": "Dark & Wild",
            "año": "2014",
            "descripcion": "Su primer álbum de estudio completo que estableció su identidad musical única combinando hip-hop con elementos pop.",
            "tracks_destacadas": ["Danger", "War of Hormone", "Hip Hop Lover", "Let Me Know"],
            "concepto": "Exploración de la juventud rebelde y las emociones intensas",
            "ventas": "200,000+ copias"
        },
        {
            "titulo": "Wings", 
            "año": "2016",
            "descripcion": "Un álbum conceptual revolucionario inspirado en 'Demian' de Hermann Hesse, explorando temas de tentación y crecimiento personal.",
            "tracks_destacadas": ["Blood Sweat & Tears", "Begin", "Lie", "Stigma", "First Love"],
            "concepto": "Tentación, crecimiento personal y autoaceptación",
            "ventas": "2.5+ millones de copias"
        },
        {
            "titulo": "Love Yourself: Her",
            "año": "2017", 
            "descripcion": "Inicio de la serie Love Yourself, enfocándose en el amor propio y las relaciones. Incluye el hit mundial 'DNA'.",
            "tracks_destacadas": ["DNA", "MIC Drop", "Go Go", "Best Of Me"],
            "concepto": "Descubrimiento del amor verdadero",
            "ventas": "1.5+ millones de copias"
        },
        {
            "titulo": "Love Yourself: Tear",
            "año": "2018",
            "descripcion": "Su primer #1 en Billboard 200. Explora el dolor de la separación y la pérdida con una profundidad emocional increíble.",
            "tracks_destacadas": ["Fake Love", "The Truth Untold", "Singularity", "Euphoria"],
            "concepto": "Dolor de la separación y autodescubrimiento",
            "ventas": "2.2+ millones de copias"
        },
        {
            "titulo": "Love Yourself: Answer",
            "año": "2018",
            "descripcion": "Compilación y conclusión épica de la serie Love Yourself con nuevas canciones que completan la narrativa.",
            "tracks_destacadas": ["IDOL", "I'm Fine", "Answer: Love Myself", "Epiphany"],
            "concepto": "Conclusión del viaje hacia el amor propio",
            "ventas": "2.0+ millones de copias"
        },
        {
            "titulo": "Map of the Soul: Persona",
            "año": "2019",
            "descripcion": "Exploración de diferentes personalidades y facetas del ser. Incluye colaboración con Halsey en 'Boy With Luv'.",
            "tracks_destacadas": ["Boy With Luv (feat. Halsey)", "Make It Right", "Jamais Vu", "Dionysus"],
            "concepto": "Exploración de la psique humana y diferentes personas",
            "ventas": "3.2+ millones de copias"
        },
        {
            "titulo": "Map of the Soul: 7",
            "año": "2020",
            "descripcion": "Su álbum más personal y ambicioso, celebrando 7 años juntos y explorando las profundidades de su journey.",
            "tracks_destacadas": ["ON", "Black Swan", "My Time", "Inner Child", "Friends"],
            "concepto": "Reflexión sobre 7 años de carrera y crecimiento personal",
            "ventas": "4.1+ millones de copias"
        },
        {
            "titulo": "BE", 
            "año": "2020",
            "descripcion": "Álbum íntimo creado durante la pandemia, mostrando sus emociones más honestas y vulnerables.",
            "tracks_destacadas": ["Dynamite", "Life Goes On", "Blue & Grey", "Telepathy"],
            "concepto": "Emociones durante la pandemia y esperanza",
            "ventas": "2.6+ millones de copias"
        },
        {
            "titulo": "Proof",
            "año": "2022",
            "descripcion": "Álbum antológico que celebra 9 años de BTS con sus mayores éxitos y nuevas canciones emotivas.",
            "tracks_destacadas": ["Yet To Come", "Run BTS", "For Youth", "Born Singer"],
            "concepto": "Celebración del pasado y promesa del futuro",
            "ventas": "3.0+ millones de copias"
        }
    ]
    
    for album in albums:
        st.markdown(f"""
        <div class='album-card'>
            <h3 style='color: #6a0dad; font-size: 2rem; margin-bottom: 10px;'>🎼 {album['titulo']} ({album['año']})</h3>
            <div style='display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-top: 20px;'>
                <div>
                    <p style='color: #6a0dad; font-size: 1.1rem; line-height: 1.6;'>{album['descripcion']}</p>
                    <div style='background: rgba(186, 85, 211, 0.1); padding: 15px; border-radius: 10px; margin: 15px 0;'>
                        <p style='color: #8a2be2;'><strong>💡 Concepto:</strong> {album['concepto']}</p>
                        <p style='color: #8a2be2;'><strong>📊 Ventas:</strong> {album['ventas']}</p>
                    </div>
                </div>
                <div class='song-list'>
                    <h4 style='color: #8a2be2; margin-bottom: 15px;'>🎵 Tracks Destacadas:</h4>
                    <ul style='color: #6a0dad;'>
        """, unsafe_allow_html=True)
        
        for track in album['tracks_destacadas']:
            st.markdown(f"<li>{track}</li>", unsafe_allow_html=True)
        
        st.markdown("</ul></div></div></div>", unsafe_allow_html=True)

elif disco_menu == "🤝 Colaboraciones Especiales":
    st.markdown("""
    <h2 style='color: #6a0dad; text-align: center; margin: 30px 0;'>🤝 Colaboraciones Internacionales</h2>
    """, unsafe_allow_html=True)
    
    collaborations = [
        {
            "titulo": "Waste It On Me",
            "artista": "Steve Aoki ft. BTS",
            "año": "2018",
            "descripcion": "La primera colaboración oficial de BTS con un artista occidental, fusionando EDM con su estilo único."
        },
        {
            "titulo": "Boy With Luv",
            "artista": "BTS ft. Halsey", 
            "año": "2019",
            "descripcion": "Una colaboración que rompió múltiples records y mostró la química perfecta entre BTS y Halsey."
        },
        {
            "titulo": "Savage Love (Remix)",
            "artista": "Jason Derulo ft. BTS",
            "año": "2020", 
            "descripcion": "Remix que llevó la canción al #1 en múltiples países y mostró la versatilidad de BTS."
        },
        {
            "titulo": "Left and Right",
            "artista": "Charlie Puth ft. Jungkook",
            "año": "2022",
            "descripcion": "Colaboración solista de Jungkook que demostró su capacidad individual en el mercado internacional."
        },
        {
            "titulo": "Bad Decisions",
            "artista": "Benny Blanco, BTS & Snoop Dogg",
            "año": "2022",
            "descripcion": "Una colaboración inesperada que fusionó generaciones y géneros musicales."
        }
    ]
    
    for collab in collaborations:
        st.markdown(f"""
        <div class='album-card'>
            <h3 style='color: #6a0dad;'>🎵 {collab['titulo']}</h3>
            <p style='color: #8a2be2; font-size: 1.2rem; margin: 10px 0;'><strong>{collab['artista']} ({collab['año']})</strong></p>
            <p style='color: #6a0dad; font-size: 1.1rem; line-height: 1.6;'>{collab['descripcion']}</p>
        </div>
        """, unsafe_allow_html=True)


else:  # Hits Principales
    st.markdown("""
    <h2 style='color: #6a0dad; text-align: center; margin: 30px 0;'>📈 Sus Mayores Hits Mundiales</h2>
    """, unsafe_allow_html=True)
    
    hits = [
        {
            "titulo": "Dynamite",
            "año": "2020",
            "logro": "Primer #1 en Billboard Hot 100",
            "streams": "1.7B+ views en YouTube",
            "descripcion": "Su primer hit completamente en inglés que los catapultó al estrellato mundial absoluto."
        },
        {
            "titulo": "Butter", 
            "año": "2021",
            "logro": "7 semanas consecutivas #1 Billboard",
            "streams": "800M+ views en YouTube",
            "descripcion": "Un hit veraniego que dominó las radios mundiales y confirmó su estatus global."
        },
        {
            "titulo": "Permission to Dance",
            "año": "2021", 
            "logro": "#1 Billboard Hot 100",
            "streams": "600M+ views en YouTube",
            "descripcion": "Una canción de esperanza y positividad que resonó durante tiempos difíciles."
        },
        {
            "titulo": "Blood Sweat & Tears",
            "año": "2016",
            "logro": "Primer MV en alcanzar 100M views",
            "streams": "400M+ views en YouTube", 
            "descripcion": "El hit que los estableció como artistas conceptuales y visuales únicos."
        },
        {
            "titulo": "DNA",
            "año": "2017",
            "logro": "Primer top 10 en Billboard",
            "streams": "1.5B+ views en YouTube",
            "descripcion": "La canción que introdujo a BTS al público occidental de manera masiva."
        },
        {
            "titulo": "Fake Love",
            "año": "2018",
            "logro": "Primer #1 en Billboard 200 (álbum)",
            "streams": "900M+ views en YouTube",
            "descripcion": "Un hit emocionalmente poderoso que mostró su madurez artística."
        }
    ]
    
    for hit in hits:
        st.markdown(f"""
        <div class='album-card'>
            <div style='display: flex; justify-content: space-between; align-items: start; flex-wrap: wrap;'>
                <div style='flex: 1; min-width: 300px;'>
                    <h3 style='color: #6a0dad; font-size: 1.8rem;'>🎵 {hit['titulo']}</h3>
                    <p style='color: #8a2be2; font-size: 1.2rem; margin: 10px 0;'><strong>({hit['año']})</strong></p>
                    <p style='color: #6a0dad; font-size: 1.1rem; line-height: 1.6; margin-bottom: 15px;'>{hit['descripcion']}</p>
                </div>
                <div style='flex: 1; min-width: 250px; margin-left: 20px;'>
                    <div style='background: rgba(186, 85, 211, 0.1); padding: 15px; border-radius: 10px;'>
                        <p style='color: #8a2be2;'><strong>🏆 Logro:</strong> {hit['logro']}</p>
                        <p style='color: #8a2be2;'><strong>📊 Streams:</strong> {hit['streams']}</p>
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# Estadísticas finales
st.markdown("""
<div style='background: linear-gradient(135deg, #e8d5ff, #f0e6ff); padding: 40px; border-radius: 25px; 
           margin: 50px 0; text-align: center; border: 3px solid #ba55d3;'>
    <h2 style='color: #6a0dad; margin-bottom: 30px;'>🎖️ Impacto Musical de BTS</h2>
    <div style='display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px;'>
        <div style='background: rgba(186, 85, 211, 0.1); padding: 20px; border-radius: 15px;'>
            <h3 style='color: #8a2be2;'>9</h3>
            <p style='color: #6a0dad;'>Álbumes de Estudio</p>
        </div>
        <div style='background: rgba(186, 85, 211, 0.1); padding: 20px; border-radius: 15px;'>
            <h3 style='color: #8a2be2;'>6</h3>
            <p style='color: #6a0dad;'>#1 en Billboard 200</p>
        </div>
        <div style='background: rgba(186, 85, 211, 0.1); padding: 20px; border-radius: 15px;'>
            <h3 style='color: #8a2be2;'>100+</h3>
            <p style='color: #6a0dad;'>Canciones Lanzadas</p>
        </div>
        <div style='background: rgba(186, 85, 211, 0.1); padding: 20px; border-radius: 15px;'>
            <h3 style='color: #8a2be2;'>20M+</h3>
            <p style='color: #6a0dad;'>Álbumes Vendidos</p>
        </div>
    </div>
    <p style='color: #8a2be2; font-size: 1.3rem; font-style: italic; margin-top: 30px;'>
        "음악으로 세상을 하나로" - Uniendo el mundo a través de la música
    </p>
</div>
""", unsafe_allow_html=True)