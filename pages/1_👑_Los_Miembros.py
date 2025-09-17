import streamlit as st

# Configuración de la página
st.set_page_config(
    page_title="👑 Los Miembros - BTS Universe",
    page_icon="👑",
    layout="wide"
)

# CSS personalizado
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #e8d5ff 0%, #f0e6ff 100%);
    }
    .member-card {
        background: linear-gradient(145deg, #f0e6ff, #e8d5ff);
        padding: 30px;
        border-radius: 20px;
        margin: 20px 0;
        border: 2px solid #ba55d3;
        box-shadow: 0 8px 16px rgba(147, 112, 219, 0.3);
        transition: transform 0.3s ease;
    }
    .member-card:hover {
        transform: translateY(-5px);
    }
    .member-info {
        background: rgba(186, 85, 211, 0.1);
        padding: 20px;
        border-radius: 15px;
        margin: 15px 0;
    }
    .menu-container {
        background: rgba(147, 112, 219, 0.15);
        padding: 20px;
        border-radius: 15px;
        margin: 20px 0;
    }
    .individual-member {
        background: linear-gradient(145deg, #f0e6ff, #e8d5ff);
        padding: 40px;
        margin: 30px 0;
        border-radius: 25px;
        border: 3px solid #ba55d3;
        box-shadow: 0 10px 20px rgba(147, 112, 219, 0.4);
    }
    .group-info-card {
        background: rgba(186, 85, 211, 0.1);
        padding: 20px;
        border-radius: 15px;
        margin: 10px;
    }
</style>
""", unsafe_allow_html=True)

# Título principal
st.markdown("""
<h1 style='text-align: center; color: #6a0dad; font-size: 3.5rem; margin-bottom: 30px; text-shadow: 3px 3px 6px rgba(106, 13, 173, 0.4);'>
    👑 Los 7 Miembros de BTS 👑
</h1>
""", unsafe_allow_html=True)

# Descripción introductoria
st.markdown("""
<div style='background: rgba(147, 112, 219, 0.1); padding: 25px; border-radius: 15px; margin: 25px 0; text-align: center;'>
    <p style='font-size: 1.3rem; color: #6a0dad; line-height: 1.6;'>
        Conoce a los siete talentosos artistas que forman BTS. Cada miembro aporta su personalidad única, 
        talento especial y carisma individual que juntos crean la magia que conocemos como BTS.
    </p>
</div>
""", unsafe_allow_html=True)

# Menú interno para navegación
st.markdown("""
<div class='menu-container'>
    <h3 style='color: #6a0dad; text-align: center; margin-bottom: 15px;'>🔍 Explora por Miembro</h3>
</div>
""", unsafe_allow_html=True)

member_menu = st.selectbox(
    "Selecciona un miembro para conocer más:", 
    ["👥 Ver Todos", "🎤 RM (Líder)", "🌟 Jin (Hyung)", "🎹 Suga (Genio)", 
     "☀️ J-Hope (Sol)", "🦋 Jimin (Angel)", "🎨 V (Artista)", "🐰 Jungkook (Maknae)"],
    key="member_selector"
)

# Datos completos de los miembros
members_data = {
    "RM": {
        "nombre_real": "Kim Namjoon (김남준)",
        "nacimiento": "12 de septiembre, 1994",
        "altura": "181 cm",
        "peso": "74 kg",
        "signo": "Virgo",
        "tipo_sangre": "A",
        "posicion": "Líder, Rapper principal",
        "descripcion": "El líder carismático de BTS, conocido por su excepcional liderazgo, inteligencia y habilidades líricas profundas. RM es un autodidacta en inglés y un ávido lector con un IQ de 148.",
        "hobbies": "Leer, visitar museos, coleccionar figuras",
        "emoji": "🎤",
        "color_representativo": "#6a0dad",
        "datos_curiosos": [
            "Primer miembro en unirse a Big Hit Entertainment",
            "Ha publicado 3 mixtapes solistas: RM (2015), mono. (2018), Indigo (2022)",
            "Portavoz oficial del grupo en entrevistas internacionales",
            "Apasionado del arte y frecuente visitante de museos",
            "Aprendió inglés viendo Friends y estudiando diccionarios",
            "Su nombre artístico antes era Rap Monster",
            "Ha colaborado con múltiples artistas internacionales"
        ],
        "logros_destacados": [
            "Líder del primer grupo K-pop en Billboard Hot 100 #1",
            "Discurso en la ONU en tres ocasiones (2018, 2020, 2021)",
            "Álbum solista 'Indigo' debutó en #3 Billboard 200",
            "Embajador especial de la cultura coreana"
        ]
    },
    "Jin": {
        "nombre_real": "Kim Seokjin (김석진)",
        "nacimiento": "4 de diciembre, 1992",
        "altura": "179 cm", 
        "peso": "63 kg",
        "signo": "Sagitario",
        "tipo_sangre": "O",
        "posicion": "Vocalista, Visual, Hyung mayor",
        "descripcion": "El miembro mayor del grupo, conocido por su humor dad jokes, su voz angelical y su visual impresionante. Jin es el cocinero del grupo y siempre cuida de sus miembros menores.",
        "hobbies": "Cocinar, jugar videojuegos, pescar",
        "emoji": "🌟",
        "color_representativo": "#ff69b4",
        "datos_curiosos": [
            "Graduado en Actuación por la Universidad de Konkuk",
            "Conocido como 'Visual' y 'Worldwide Handsome'",
            "Excelente cocinero, especialmente en platos coreanos",
            "Su apodo es 'Eomma Jin' (Mamá Jin) por cuidar al grupo",
            "Fue reclutado por Big Hit mientras caminaba por la calle",
            "Dueño del restaurante japonés 'Ossu Seiromushi' con su hermano",
            "Su risa contagiosa es legendaria entre ARMY"
        ],
        "logros_destacados": [
            "Primer solista de BTS en alcanzar #1 en iTunes con 'The Astronaut'",
            "Colaboración con Coldplay en 'The Astronaut' (2022)",
            "Actor invitado en múltiples variedades coreanas",
            "Reconocido como uno de los visuals más hermosos del K-pop"
        ]
    },
    "Suga": {
        "nombre_real": "Min Yoongi (민윤기)",
        "nacimiento": "9 de marzo, 1993",
        "altura": "174 cm",
        "peso": "57 kg", 
        "signo": "Piscis",
        "tipo_sangre": "O",
        "posicion": "Rapper principal, Productor",
        "descripcion": "El genio musical del grupo, productor talentoso y rapero con letras emotivas y honestas. Suga es conocido por su personalidad directa y su amor por el sueño.",
        "hobbies": "Producir música, dormir, jugar baloncesto",
        "emoji": "🎹",
        "color_representativo": "#000000",
        "datos_curiosos": [
            "Produce música bajo el nombre 'Agust D' (Suga DT spelled backwards)",
            "Ha producido canciones para otros artistas de HYBE",
            "Comenzó en la música tocando piano clásico a los 5 años",
            "Conocido por ser el miembro más dormilón del grupo",
            "Trabajó como repartidor antes de ser trainee",
            "Sufrió una lesión de hombro que lo mantuvo alejado de los bailes por un tiempo",
            "Es el miembro más introvertido pero el más directo hablando"
        ],
        "logros_destacados": [
            "Trilogía Agust D: Agust D (2016), D-2 (2020), D-DAY (2023)",
            "Primer solista de BTS en realizar gira mundial solista",
            "Ha producido para IU, Halsey, y otros artistas reconocidos",
            "'D-DAY' debutó en #2 Billboard 200"
        ]
    },
    "J-Hope": {
        "nombre_real": "Jung Hoseok (정호석)",
        "nacimiento": "18 de febrero, 1994",
        "altura": "177 cm",
        "peso": "65 kg",
        "signo": "Acuario", 
        "tipo_sangre": "A",
        "posicion": "Rapper principal, Bailarín principal, Sub-vocalista",
        "descripcion": "El sol radiante del grupo, conocido por su energía contagiosa, habilidades de baile excepcionales y personalidad alegre que siempre levanta el ánimo del grupo.",
        "hobbies": "Bailar, hacer compras, coleccionar zapatillas",
        "emoji": "☀️",
        "color_representativo": "#ffa500",
        "datos_curiosos": [
            "Fue bailarín callejero antes de unirse a BTS",
            "Su sonrisa es considerada la más brillante del K-pop",
            "Mentor principal de baile para todos los miembros",
            "Su energía positiva es legendaria entre ARMY",
            "Originalmente audicionó solo para bailar, no para rapear",
            "Es el único miembro que no nació en Seúl o Busan",
            "Su stage presence es considerada una de las mejores del K-pop"
        ],
        "logros_destacados": [
            "Hope World (2018) fue el primer mixtape de BTS en Billboard 200",
            "Jack In The Box (2022) - álbum solista experimental",
            "Headliner en Lollapalooza 2022 (primer idol K-pop solista)",
            "Coreógrafo principal de muchas canciones de BTS"
        ]
    },
    "Jimin": {
        "nombre_real": "Park Jimin (박지민)",
        "nacimiento": "13 de octubre, 1995",
        "altura": "175 cm",
        "peso": "60 kg",
        "signo": "Libra",
        "tipo_sangre": "A",
        "posicion": "Vocalista principal, Bailarín principal",
        "descripcion": "Conocido por su voz única y angelical, movimientos de baile elegantes y su personalidad encantadora. Jimin es perfeccionista y siempre se esfuerza por dar lo mejor de sí.",
        "hobbies": "Bailar, hacer ejercicio, pasar tiempo con amigos",
        "emoji": "🦋",
        "color_representativo": "#ffb6c1",
        "datos_curiosos": [
            "Estudió danza contemporánea en la Escuela de Artes de Busan",
            "Último miembro en unirse al grupo antes del debut",
            "Conocido por su flexibilidad y técnica de baile impecable",
            "Su personalidad cariñosa lo convierte en el 'mochi' del grupo",
            "Era el estudiante #1 en su escuela de danza",
            "Su voz es considerada una de las más emotivas del K-pop",
            "Extremadamente perfeccionista, a veces demasiado crítico consigo mismo"
        ],
        "logros_destacados": [
            "'Like Crazy' primer solo de miembro BTS en Billboard Hot 100 #1",
            "Álbum 'FACE' (2023) debutó en #2 Billboard 200",
            "Primer idol K-pop con dos canciones en Hot 100 simultáneamente",
            "Su interpretación de 'Serendipity' es icónica en el K-pop"
        ]
    },
    "V": {
        "nombre_real": "Kim Taehyung (김태형)",
        "nacimiento": "30 de diciembre, 1995",
        "altura": "179 cm",
        "peso": "63 kg",
        "signo": "Capricornio",
        "tipo_sangre": "AB",
        "posicion": "Vocalista, Visual, Dancer",
        "descripcion": "Conocido por su voz profunda y distinctive, personalidad única y artística, y su amor por las artes. V es el miembro más impredecible y creativo del grupo.",
        "hobbies": "Fotografía, tocar el saxofón, ver anime",
        "emoji": "🎨",
        "color_representativo": "#800080",
        "datos_curiosos": [
            "Tiene una personalidad '4D' (impredecible y única)",
            "Apasionado fotógrafo, sus fotos son muy populares",
            "Actor en el drama 'Hwarang' (2016)",
            "Su voz baritono es una de las más reconocibles del K-pop",
            "Fue un 'miembro secreto' hasta poco antes del debut",
            "Colecciona ropa vintage y tiene un estilo único",
            "Su expresividad facial es legendaria en las performances"
        ],
        "logros_destacados": [
            "Álbum 'Layover' (2023) - debut solista muy exitoso",
            "'Love Me Again' y 'Rainy Days' éxitos en charts mundiales",
            "Actor reconocido en 'Hwarang' y próximamente en más dramas",
            "Sus fotos en Instagram rompen records de likes regularmente"
        ]
    },
    "Jungkook": {
        "nombre_real": "Jeon Jungkook (전정국)",
        "nacimiento": "1 de septiembre, 1997", 
        "altura": "178 cm",
        "peso": "70 kg",
        "signo": "Virgo",
        "tipo_sangre": "A",
        "posicion": "Vocalista principal, Bailarín, Centro, Maknae",
        "descripcion": "El 'Golden Maknae' (maknae dorado), talentoso en todas las áreas artísticas. Jungkook es el miembro más joven pero también uno de los más versátiles y completos.",
        "hobbies": "Hacer ejercicio, dibujar, jugar videojuegos, boxeo",
        "emoji": "🐰",
        "color_representativo": "#ff0000",
        "datos_curiosos": [
            "Debutó a los 15 años, el miembro más joven",
            "Excelente en deportes, arte, canto, baile y rap",
            "Comenzó como trainee a los 13 años",
            "Su versatilidad le ganó el título de 'Golden Maknae'",
            "Rechazó ofertas de 7 compañías para unirse a Big Hit",
            "Es ambidiestro (puede usar ambas manos igualmente bien)",
            "Su cover de 'Nothing Like Us' de Justin Bieber es legendario"
        ],
        "logros_destacados": [
            "Álbum 'GOLDEN' (2023) - debut solista muy exitoso",
            "'Seven' y '3D' alcanzaron #1 en Billboard Hot 100",
            "Primer solista K-pop en Billboard Global 200 #1",
            "Sus covers en SoundCloud han sido reproducidos millones de veces"
        ]
    }
}

# Mostrar información según selección
if member_menu == "👥 Ver Todos":
    st.markdown("""
    <h2 style='color: #6a0dad; text-align: center; margin: 30px 0;'>💜 Los Siete Diamantes de BTS 💜</h2>
    """, unsafe_allow_html=True)
    
    # Mostrar todos los miembros en cards compactas
    for member, info in members_data.items():
        st.markdown(f"""
        <div class='member-card'>
            <div style='display: grid; grid-template-columns: 1fr 2fr; gap: 30px; align-items: start;'>
                <div>
                    <div style='text-align: center; background: rgba(186, 85, 211, 0.1); padding: 20px; border-radius: 15px;'>
                        <h3 style='color: #6a0dad; font-size: 2rem; margin-bottom: 5px;'>{info['emoji']} {member}</h3>
                        <h4 style='color: #8a2be2; margin-bottom: 15px; font-size: 1.1rem;'>{info['nombre_real']}</h4>
                        <div style='font-size: 0.95rem; color: #6a0dad;'>
                            <p><strong>📅 Nacimiento:</strong> {info['nacimiento']}</p>
                            <p><strong>📏 Altura:</strong> {info['altura']}</p>
                            <p><strong>⭐ Signo:</strong> {info['signo']}</p>
                        </div>
                    </div>
                </div>
                <div>
                    <div class='member-info'>
                        <p style='color: #8a2be2; font-weight: bold; margin-bottom: 10px;'>🎯 Posición: {info['posicion']}</p>
                        <p style='color: #6a0dad; font-style: italic; line-height: 1.5; margin-bottom: 15px;'>{info['descripcion']}</p>
                        <p style='color: #8a2be2; margin-bottom: 10px;'><strong>🎨 Hobbies:</strong> {info['hobbies']}</p>
                        <div style='background: rgba(147, 112, 219, 0.1); padding: 10px; border-radius: 8px; margin-top: 15px;'>
                            <p style='color: #6a0dad; font-size: 0.9rem; margin: 0;'><strong>✨ Dato curioso:</strong> {info['datos_curiosos'][0]}</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

else:
    # Extraer el nombre del miembro de la selección
    member_name = member_menu.split(" ")[1] if " " in member_menu else member_menu
    member_name = member_name.split(" (")[0]  # Remover texto entre paréntesis
    
    if member_name in members_data:
        info = members_data[member_name]
        
        # Header del miembro individual
        st.markdown(f"""
        <div class='individual-member'>
            <div style='text-align: center;'>
                <h1 style='color: {info['color_representativo']}; font-size: 4rem; margin-bottom: 10px;'>{info['emoji']} {member_name} {info['emoji']}</h1>
                <h2 style='color: #8a2be2; font-size: 2rem; margin-bottom: 10px;'>{info['nombre_real']}</h2>
                <p style='font-size: 1.4rem; color: #6a0dad; font-weight: bold; margin-bottom: 20px;'>{info['posicion']}</p>
                <div style='width: 100px; height: 4px; background: {info['color_representativo']}; margin: 0 auto; border-radius: 2px;'></div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Información detallada en columnas
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"""
            <div class='member-info'>
                <h3 style='color: #6a0dad; text-align: center; margin-bottom: 20px; border-bottom: 2px solid #ba55d3; padding-bottom: 10px;'>📋 Información Personal</h3>
                <div style='display: grid; gap: 12px;'>
                    <p><strong style='color: #8a2be2;'>🎂 Nacimiento:</strong> <span style='color: #6a0dad;'>{info['nacimiento']}</span></p>
                    <p><strong style='color: #8a2be2;'>📏 Altura:</strong> <span style='color: #6a0dad;'>{info['altura']}</span></p>
                    <p><strong style='color: #8a2be2;'>⚖️ Peso:</strong> <span style='color: #6a0dad;'>{info['peso']}</span></p>
                    <p><strong style='color: #8a2be2;'>⭐ Signo:</strong> <span style='color: #6a0dad;'>{info['signo']}</span></p>
                    <p><strong style='color: #8a2be2;'>🩸 Tipo de Sangre:</strong> <span style='color: #6a0dad;'>{info['tipo_sangre']}</span></p>
                    <p><strong style='color: #8a2be2;'>🎨 Hobbies:</strong> <span style='color: #6a0dad;'>{info['hobbies']}</span></p>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class='member-info'>
                <h3 style='color: #6a0dad; text-align: center; margin-bottom: 20px; border-bottom: 2px solid #ba55d3; padding-bottom: 10px;'>💭 Descripción</h3>
                <p style='color: #6a0dad; font-size: 1.1rem; line-height: 1.7; text-align: justify;'>
                    {info['descripcion']}
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        # Datos curiosos
        st.markdown(f"""
        <div class='member-info' style='margin-top: 30px;'>
            <h3 style='color: #6a0dad; text-align: center; margin-bottom: 25px; border-bottom: 2px solid #ba55d3; padding-bottom: 10px;'>✨ Datos Curiosos</h3>
            <div style='display: grid; grid-template-columns: repeat(auto-fit, minmax(400px, 1fr)); gap: 15px;'>
        """, unsafe_allow_html=True)
        
        for i, dato in enumerate(info['datos_curiosos']):
            st.markdown(f"""
                <div style='background: rgba(147, 112, 219, 0.1); padding: 15px; border-radius: 10px; border-left: 4px solid {info['color_representativo']};'>
                    <p style='color: #6a0dad; margin: 0; font-size: 1rem;'>{dato}</p>
                </div>
            """, unsafe_allow_html=True)
        
        st.markdown("</div></div>", unsafe_allow_html=True)
        
        # Logros destacados
        st.markdown(f"""
        <div class='member-info' style='margin-top: 30px;'>
            <h3 style='color: #6a0dad; text-align: center; margin-bottom: 25px; border-bottom: 2px solid #ba55d3; padding-bottom: 10px;'>🏆 Logros Destacados</h3>
            <div style='display: grid; grid-template-columns: repeat(auto-fit, minmax(350px, 1fr)); gap: 15px;'>
        """, unsafe_allow_html=True)
        
        for logro in info['logros_destacados']:
            st.markdown(f"""
                <div style='background: linear-gradient(135deg, rgba(147, 112, 219, 0.1), rgba(186, 85, 211, 0.1)); 
                           padding: 18px; border-radius: 12px; border: 2px solid {info['color_representativo']}; 
                           box-shadow: 0 4px 8px rgba(147, 112, 219, 0.2);'>
                    <p style='color: #6a0dad; margin: 0; font-size: 1.05rem; font-weight: 500;'>🌟 {logro}</p>
                </div>
            """, unsafe_allow_html=True)
        
        st.markdown("</div></div>", unsafe_allow_html=True)

# Información grupal adicional
st.markdown("""
<div style='background: rgba(147, 112, 219, 0.1); padding: 40px; border-radius: 25px; margin: 50px 0; border: 2px solid #ba55d3;'>
    <h2 style='color: #6a0dad; text-align: center; margin-bottom: 30px; font-size: 2.2rem;'>🤝 La Magia de BTS como Grupo</h2>
    <div style='display: grid; grid-template-columns: repeat(auto-fit, minwidth(300px, 1fr)); gap: 20px;'>
        <div class='group-info-card'>
            <h4 style='color: #8a2be2; margin-bottom: 15px; font-size: 1.3rem;'>🎤 Línea Vocal</h4>
            <p style='color: #6a0dad; font-size: 1.05rem; line-height: 1.6;'><strong>Jin, Jimin, V, Jungkook</strong> - Cuatro voces únicas que se complementan perfectamente, desde la dulzura de Jin hasta la potencia de Jungkook.</p>
        </div>
        <div class='group-info-card'>
            <h4 style='color: #8a2be2; margin-bottom: 15px; font-size: 1.3rem;'>🎵 Línea Rap</h4>
            <p style='color: #6a0dad; font-size: 1.05rem; line-height: 1.6;'><strong>RM, Suga, J-Hope</strong> - Tres rappers con estilos únicos que dominan el hip-hop: lírica profunda, producción genial y energía pura.</p>
        </div>
        <div class='group-info-card'>
            <h4 style='color: #8a2be2; margin-bottom: 15px; font-size: 1.3rem;'>💃 Línea Dance</h4>
            <p style='color: #6a0dad; font-size: 1.05rem; line-height: 1.6;'><strong>J-Hope, Jimin, Jungkook</strong> - Los principales bailarines que crean las coreografías icónicas y sincronizan perfectamente al grupo.</p>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Footer con mensaje inspiracional
st.markdown("""
<div style='text-align: center; margin: 50px 0; padding: 30px; 
           background: linear-gradient(135deg, #e8d5ff, #f0e6ff); 
           border-radius: 20px; border: 2px solid #ba55d3;'>
    <h3 style='color: #6a0dad; margin-bottom: 15px;'>💜 Mensaje de BTS 💜</h3>
    <p style='color: #8a2be2; font-size: 1.2rem; font-style: italic; line-height: 1.6;'>
        "Siete personas diferentes se unieron para crear algo hermoso. <br>
        Nuestras diferencias nos hacen más fuertes, y juntos somos BTS."
    </p>
    <p style='color: #6a0dad; margin-top: 20px; font-weight: bold;'>
        🌟 RM • Jin • Suga • J-Hope • Jimin • V • Jungkook 🌟
    </p>
</div>
""", unsafe_allow_html=True)