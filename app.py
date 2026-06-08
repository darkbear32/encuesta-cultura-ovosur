import streamlit as st
from PIL import Image
from datetime import datetime
import uuid

from modulos.google_sheets import guardar_respuestas


# ==================================
# CONFIGURACIÓN
# ==================================

st.set_page_config(
    page_title="Encuesta Cultura Ovosur",
    layout="wide"
)

def mostrar_progreso():

    progreso = {
        1: 0.20,
        2: 0.40,
        3: 0.60,
        4: 0.80,
        5: 1.00
    }

    if st.session_state.pagina <= 5:

        st.progress(
            progreso[
                st.session_state.pagina
            ]
        )

# ==================================
# SESSION STATE
# ==================================

if "pagina" not in st.session_state:
    st.session_state.pagina = 1

if "grupo_puesto" not in st.session_state:
    st.session_state.grupo_puesto = None

if "equipo" not in st.session_state:
    st.session_state.equipo = None

if "area" not in st.session_state:
    st.session_state.area = None

if "ocai" not in st.session_state:
    st.session_state.ocai = {}

if "encuesta_complementaria" not in st.session_state:
    st.session_state.encuesta_complementaria = {}

if "encuesta_enviada" not in st.session_state:
    st.session_state.encuesta_enviada = False

if "id_encuesta" not in st.session_state:
    st.session_state.id_encuesta = str(uuid.uuid4())

if "grupo_puesto_widget" not in st.session_state:
    st.session_state.grupo_puesto_widget = None

if "equipo_widget" not in st.session_state:
    st.session_state.equipo_widget = None

if "area_widget" not in st.session_state:
    st.session_state.area_widget = None

for i in range(1, 12):

    clave = f"p{i}_widget"

    if clave not in st.session_state:
        st.session_state[clave] = None


# ==================================
# FUNCIONES NAVEGACIÓN
# ==================================

def siguiente():
    st.session_state.pagina += 1

def anterior():
    st.session_state.pagina -= 1

def siguiente_desde_pagina2():

    st.session_state.grupo_puesto = (
        st.session_state.grupo_puesto_widget
    )

    st.session_state.equipo = (
        st.session_state.equipo_widget
    )

    st.session_state.area = (
        st.session_state.area_widget
    )

    st.session_state.pagina = 3

def siguiente_desde_pagina4():

    st.session_state.encuesta_complementaria = {

        "p1": st.session_state.p1_widget,
        "p2": st.session_state.p2_widget,
        "p3": st.session_state.p3_widget,
        "p4": st.session_state.p4_widget,
        "p5": st.session_state.p5_widget,
        "p6": st.session_state.p6_widget,
        "p7": st.session_state.p7_widget,
        "p8": st.session_state.p8_widget,
        "p9": st.session_state.p9_widget,
        "p10": st.session_state.p10_widget,
        "p11": st.session_state.p11_widget
    }

    st.session_state.pagina = 5

# ==================================
# PREGUNTAS OCAI
# ==================================

preguntas_ocai = {

    "1. Características dominantes": {
        "A": "La organización es un lugar muy personal. Es como una familia extendida. Las personas parecen compartir mucho de sí mismas.",
        "B": "La organización es muy dinámica y emprendedora. Las personas están dispuestas a arriesgarse y asumir riesgos.",
        "C": "La organización está muy orientada a resultados. Una preocupación principal es cumplir con el trabajo/ resultado. Las personas son muy competitivas y orientadas al logro.",
        "D": "La organización es un lugar muy controlado y estructurado. Los procedimientos formales generalmente gobiernan lo que hacen las personas."
    },

    "2. Liderazgo organizacional": {
        "A": "El liderazgo en la organización generalmente se considera como ejemplar (ejemplo de)  en mentoría, facilitación o apoyo al desarrollo de personas",
        "B": "El liderazgo en la organización generalmente se considera como ejemplar en emprendimiento, innovación o toma de riesgos.",
        "C": "El liderazgo en la organización generalmente se considera como ejemplar en un enfoque directo/practico, agresivo con los metas (exigente) y orientado a resultados.",
        "D": "El liderazgo en la organización generalmente se considera como ejemplar en coordinación, organización o buen funcionamiento de operaciones fluidas."
    },

    "3. Gestión de empleados": {
        "A": "El estilo de gestión en la organización se caracteriza por trabajo en equipo, consenso y participación.",
        "B": "El estilo de gestión en la organización se caracteriza por la toma de riesgos individual, innovación, libertad y singularidad.",
        "C": "El estilo de gestión en la organización se caracteriza por competitividad intensa (exigente), altas exigencias y logro.",
        "D": "El estilo de gestión en la organización se caracteriza por seguridad laboral, conformidad, previsibilidad y estabilidad en las relaciones."
    },

    "4. Cohesión organizacional": {
        "A": "Lo que mantiene unida a la organización es la lealtad y la confianza mutua. El compromiso con esta organización es alto.",
        "B": "Lo que mantiene unida a la organización es el compromiso con la innovación y el desarrollo. Hay énfasis en estar a la vanguardia.",
        "C": "Lo que mantiene unida a la organización es el énfasis en el logro de resultados y el cumplimiento de objetivos.",
        "D": "Lo que mantiene unida a la organización son las reglas y políticas formales. Mantener un funcionamiento bien coordinado (operaciones fluidas) es importante."
    },

    "5. Énfasis estratégicos": {
        "A": "La organización enfatiza el desarrollo humano. Predominan la alta confianza, la apertura y la participación constante.",
        "B": "La organización enfatiza adquirir nuevos recursos y crear nuevos desafíos. Se valoran probar cosas nuevas y buscar oportunidades.",
        "C": "La organización enfatiza acciones competitivas y logro. Alcanzar metas ambiciosas (exigentes) y ganar en el mercado es muy importante.",
        "D": "La organización enfatiza la permanencia y la estabilidad. La eficiencia, el control y el buen funcionamiento de las operaciones (operaciones fluidas) son importantes."
    },

    "6. Criterios de éxito": {
        "A": "La organización define el éxito en función del desarrollo de recursos humanos, trabajo en equipo, compromiso de los empleados y preocupación por las personas.",
        "B": "La organización define el éxito en función de tener los productos más únicos o nuevos. Es líder en productos e innovación.",
        "C": "La organización define el éxito en función de ganar en el mercado y superar a la competencia. El liderazgo competitivo en el mercado es fundamental.",
        "D": "La organización define el éxito en función de la eficiencia, la entrega confiable, el buen cumplimiento de la programación (la programación fluida) y la producción de bajo costo, son críticas."
    }

}

# ==================================
# CONSTRUIR REGISTRO
# ==================================

def construir_registro():

    registro = {

        "id_encuesta":
            st.session_state.id_encuesta,
        
        "fecha_registro":
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

        "timestamp":
            int(datetime.now().timestamp()),

        "grupo_puesto":
            st.session_state.grupo_puesto,

        "equipo":
            st.session_state.equipo,

        "area":
            st.session_state.area
    }

    # OCAI

    dimensiones = [

        "1. Características dominantes",
        "2. Liderazgo organizacional",
        "3. Gestión de empleados",
        "4. Cohesión organizacional",
        "5. Énfasis estratégicos",
        "6. Criterios de éxito"
    ]

    for dimension in dimensiones:

        respuestas = st.session_state.ocai.get(
            dimension,
            {}
        )

        registro[f"{dimension}_A"] = respuestas.get("A", 0)
        registro[f"{dimension}_B"] = respuestas.get("B", 0)
        registro[f"{dimension}_C"] = respuestas.get("C", 0)
        registro[f"{dimension}_D"] = respuestas.get("D", 0)

    # Encuesta complementaria

    comp = st.session_state.get(
    "encuesta_complementaria",
    {}
    )

    registro["decision_abierta"] = comp.get("p1", "")
    registro["decision_principal"] = comp.get("p2", "")

    registro["errores_abierta"] = comp.get("p3", "")
    registro["errores_principal"] = comp.get("p4", "")

    registro["crecimiento_abierta"] = comp.get("p5", "")
    registro["crecimiento_principal"] = comp.get("p6", "")

    registro["ambiente_abierta"] = comp.get("p7", "")
    registro["ambiente_principal"] = comp.get("p8", "")

    registro["colaboracion_abierta"] = comp.get("p9", "")
    registro["colaboracion_principal"] = comp.get("p10", "")

    registro["ovosur_es"] = comp.get("p11", "")

    # Perfiles

    perfil_ocai = calcular_perfil_ocai()

    registro["ocai_clan"] = perfil_ocai["clan"]
    registro["ocai_adhocracia"] = perfil_ocai["adhocracia"]
    registro["ocai_mercado"] = perfil_ocai["mercado"]
    registro["ocai_jerarquia"] = perfil_ocai["jerarquia"]

    perfil_comp = calcular_perfil_complementario()

    registro["comp_clan"] = perfil_comp["clan"]
    registro["comp_adhocracia"] = perfil_comp["adhocracia"]
    registro["comp_mercado"] = perfil_comp["mercado"]
    registro["comp_jerarquia"] = perfil_comp["jerarquia"]
        
    return registro


# ==================================
# CALCULAR PERFILES
# ==================================

# Calculo Perfil OCAI

def calcular_perfil_ocai():

    dimensiones = [
        "1. Características dominantes",
        "2. Liderazgo organizacional",
        "3. Gestión de empleados",
        "4. Cohesión organizacional",
        "5. Énfasis estratégicos",
        "6. Criterios de éxito"
    ]

    clan = 0
    adhocracia = 0
    mercado = 0
    jerarquia = 0

    for dimension in dimensiones:

        respuestas = st.session_state.ocai[dimension]

        clan += respuestas["A"]
        adhocracia += respuestas["B"]
        mercado += respuestas["C"]
        jerarquia += respuestas["D"]

    return {
        "clan": round(clan / 6, 2),
        "adhocracia": round(adhocracia / 6, 2),
        "mercado": round(mercado / 6, 2),
        "jerarquia": round(jerarquia / 6, 2)
    }

# Calculo Perfil Complementario

def calcular_perfil_complementario():

    comp = st.session_state.encuesta_complementaria

    preguntas = [
        comp["p2"],
        comp["p4"],
        comp["p6"],
        comp["p8"],
        comp["p10"]
    ]

    clan = 0
    adhocracia = 0
    mercado = 0
    jerarquia = 0

    for respuesta in preguntas:

        if respuesta.startswith("A."):
            clan += 1

        elif respuesta.startswith("B."):
            adhocracia += 1

        elif respuesta.startswith("C."):
            mercado += 1

        elif respuesta.startswith("D."):
            jerarquia += 1

    total = len(preguntas)

    return {
        "clan": round(clan / total * 100, 2),
        "adhocracia": round(adhocracia / total * 100, 2),
        "mercado": round(mercado / total * 100, 2),
        "jerarquia": round(jerarquia / total * 100, 2)
    }


# ==================================
# PÁGINA 1
# ==================================

if st.session_state.pagina == 1:

    col1, col2, col3 = st.columns([1,2,1])

    with col2:

        logo = Image.open(
            "assets/logo_ovosur.png"
        )

        st.image(
            logo,
            width=250
        )

    st.markdown(
        "<h1 style='text-align:center;'>Encuesta de Cultura Ovosur</h1>",
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown("""
    ### Hola Ovosureño,

    Esta breve encuesta es para conocer tu percepción sobre la cultura de Ovosur.

    Tiene dos partes y cada una cuenta con instrucciones específicas.

    Las respuestas son totalmente anónimas y solo se puede responder una sola vez.

    Muchas gracias por tu colaboración.
    """)

    st.button(
        "Continuar",
        on_click=siguiente,
        use_container_width=True
    )

# ==================================
# PÁGINA 2
# ==================================

elif st.session_state.pagina == 2:

    st.header("Datos Generales")

    if st.session_state.grupo_puesto and st.session_state.grupo_puesto_widget is None:
        st.session_state.grupo_puesto_widget = st.session_state.grupo_puesto

    if st.session_state.equipo and st.session_state.equipo_widget is None:
        st.session_state.equipo_widget = st.session_state.equipo

    if st.session_state.area and st.session_state.area_widget is None:
        st.session_state.area_widget = st.session_state.area

    st.radio(
        "Seleccione el grupo de puesto",
        [
            "Operario / Auxiliar",
            "Contribuidor individual",
            "Mando medio",
            "Gerencia alta"
        ],
        key="grupo_puesto_widget",
    )

    st.radio(
        "Seleccione el equipo",
        [
            "Perú y Ecuador",
            "Chile",
            "Colombia",
            "EEUU"
        ],
        key="equipo_widget",
    )

    # Área condicional

    if st.session_state.equipo_widget == "Perú y Ecuador":

        st.radio(
            "Seleccione el Área",
            [
                "Comercial",
                "Operaciones (Producción. Mantenimiento, Calidad y Logística)",
                "Administración y Finanzas",
                "I+D",
                "Gestión Humana"
            ],
            key="area_widget",
        )

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:

        st.button(
            "Anterior",
            on_click=anterior
        )

    with col2:

        puede_continuar = (
            st.session_state.get("grupo_puesto_widget") is not None
            and st.session_state.get("equipo_widget") is not None
            and (
                st.session_state.get("equipo_widget") != "Perú y Ecuador"
                or st.session_state.get("area_widget") is not None
            )
        )

        st.button(
            "Continuar",
            on_click=siguiente_desde_pagina2,
            disabled=not puede_continuar
        )


# ==================================
# PÁGINA 3
# ==================================

elif st.session_state.pagina == 3:

    st.header("Encuesta OCAI")

    st.info("""
    Instrucciones:
            
    En cada una de las 6 preguntas, distribuye 100 puntos entre las cuatro alternativas (A, B, C, D) 
    dependiendo de cuánto se parezca a tu organización.

    El número de puntos asignado debe reflejar el grado en que la alternativa describe tu organización 
    (ej. si una es muy similar, dale 50 puntos; si otra es moderada, 30; y así sucesivamente). 
    Asegúrate de que la suma total por pregunta dé exactamente 100.       

    """)

    dimensiones_correctas = 0

    for dimension, opciones in preguntas_ocai.items():

        st.subheader(dimension)

        respuestas_dimension = {}

        for letra, descripcion in opciones.items():

            col1, col2 = st.columns([8,1])

            with col1:

                st.write(
                    f"**{letra}.** {descripcion}"
                )

            with col2:

                valor = st.number_input(
                    "",
                    min_value=0,
                    max_value=100,
                    value=st.session_state.ocai.get(
                        dimension,
                        {}
                    ).get(
                        letra,
                        0
                    ),
                    key=f"{dimension}_{letra}"
                )

                respuestas_dimension[letra] = valor

        total = sum(
            respuestas_dimension.values()
        )

        if total == 100:

            st.success(
                "Total correcto: 100 puntos"
            )

            dimensiones_correctas += 1

        else:

            st.warning(
                f"Puntos asignados: {total}/100"
            )

        st.session_state.ocai[
            dimension
        ] = respuestas_dimension

        st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.button(
            "Anterior",
            on_click=anterior
        )

    with col2:

        st.button(
            "Continuar",
            on_click=siguiente,
            disabled=(
                dimensiones_correctas != 6
            )
        )


# ==================================
# PÁGINA 4
# ==================================

elif st.session_state.pagina == 4:

    st.header("Encuesta Complementaria")

    st.info("""
    Instrucciones:
            
    Responde las preguntas con sinceridad pensando en tu experiencia real del día a día en los últimos 3 meses.
            
    Recuerda que la encuesta es totalmente anónima.
    """)


    comp = st.session_state.get(
        "encuesta_complementaria",
        {}
    )

    for i in range(1, 12):

        widget = f"p{i}_widget"

        if (
            st.session_state.get(widget) is None
            and comp.get(f"p{i}") is not None
        ):
            st.session_state[widget] = comp.get(f"p{i}")

    # ==========================
    # PREGUNTA 1
    # ==========================

    p1 = st.text_area(
        "1. Cuéntanos, ¿cómo se toman normalmente las decisiones importantes en tu área? Describe una situación reciente.",
        key="p1_widget"
    )

    # ==========================
    # PREGUNTA 2
    # ==========================

    p2 = st.radio(
        "2. En la práctica, las decisiones en mi área suelen tomarse principalmente de la siguiente manera:",
        [
            "A. Se busca consenso o participación del equipo antes de decidir.",
            "B. Se da autonomía para probar nuevas ideas y actuar rápido.",
            "C. Se prioriza decidir rápido para cumplir metas y resultados.",
            "D. Se siguen niveles de aprobación o procedimientos definidos."
        ],
        key="p2_widget"
    )

    # ==========================
    # PREGUNTA 3
    # ==========================

    p3 = st.text_area(
        "3. Cuando alguien comete un error involuntario o algo no sale como se esperaba, ¿qué suele ocurrir realmente?",
        key="p3_widget"
    )

    # ==========================
    # PREGUNTA 4
    # ==========================

    p4 = st.radio(
        "4. Cuando ocurren errores o fallas, normalmente la organización:",
        [
            "A. Busca apoyar y aprender como equipo.",
            "B. Lo toma como oportunidad para experimentar y mejorar.",
            "C. Evalúa el impacto en resultados y cumplimiento.",
            "D. Revisa responsabilidades y cumplimiento del proceso."
        ],
        key="p4_widget"
    )

    # ==========================
    # PREGUNTA 5
    # ==========================

    p5 = st.text_area(
        "5. En tu experiencia, ¿qué características tienen las personas que más crecen en la empresa?",
        key="p5_widget"
    )

    # ==========================
    # PREGUNTA 6
    # ==========================

    p6 = st.radio(
        "6. Las personas que crecen en la organización suelen destacar por:",
        [
            "A. Generar colaboración y buen clima.",
            "B. Proponer ideas nuevas y desafiar lo tradicional.",
            "C. Lograr resultados y/o superar metas.",
            "D. Orden, control y seguimiento de procedimientos."
        ],
        key="p6_widget"
    )

    # ==========================
    # PREGUNTA 7
    # ==========================

    p7 = st.text_area(
        "7. Describe cómo se vive normalmente el día a día en la empresa.",
        key="p7_widget"
    )

    # ==========================
    # PREGUNTA 8
    # ==========================

    p8 = st.radio(
        "8. El ambiente de trabajo actual se caracteriza principalmente por:",
        [
            "A. Relaciones cercanas, apoyo y trabajo en equipo.",
            "B. Dinamismo y búsqueda de innovación.",
            "C. Exigencia, foco en metas y alto desempeño.",
            "D. Orden, control y seguimiento de procedimientos."
        ],
        key="p8_widget"
    )

    # ==========================
    # PREGUNTA 9
    # ==========================

    p9 = st.text_area(
        "9. ¿Cómo describirías la relación y colaboración entre áreas? ¿Qué facilita o dificulta el trabajo conjunto?",
        key="p9_widget"
    )

    # ==========================
    # PREGUNTA 10
    # ==========================

    p10 = st.radio(
        "10. La colaboración entre áreas normalmente ocurre porque:",
        [
            "A. Existe confianza o disposición para apoyarse mutuamente.",
            "B. Hay apertura para crear soluciones nuevas conjuntamente.",
            "C. Se necesita cumplir objetivos o responder rápido.",
            "D. Existen procesos o responsabilidades claramente definidas."
        ],
        key="p10_widget"
    )

    # ==========================
    # PREGUNTA 11
    # ==========================

    p11 = st.radio(
        "11. Finalmente, tomando en cuenta todas las características de la empresa. Para ti, Ovosur es una empresa:",
        [
            "A. Cercana como una familia.",
            "B. Innovadora.",
            "C. Enfocada en resultados.",
            "D. Organizada y ordenada."
        ],
        key="p11_widget"
    )

    # ==========================
    # GUARDAR EN SESSION
    # ==========================

    st.session_state.encuesta_complementaria = {
        "p1": st.session_state.get("p1_widget"),
        "p2": st.session_state.get("p2_widget"),
        "p3": st.session_state.get("p3_widget"),
        "p4": st.session_state.get("p4_widget"),
        "p5": st.session_state.get("p5_widget"),
        "p6": st.session_state.get("p6_widget"),
        "p7": st.session_state.get("p7_widget"),
        "p8": st.session_state.get("p8_widget"),
        "p9": st.session_state.get("p9_widget"),
        "p10": st.session_state.get("p10_widget"),
        "p11": st.session_state.get("p11_widget")
    }

    # ==========================
    # VALIDACIÓN
    # ==========================

    encuesta_completa = all([
        p1.strip() if p1 else "",
        p2,
        p3.strip() if p3 else "",
        p4,
        p5.strip() if p5 else "",
        p6,
        p7.strip() if p7 else "",
        p8,
        p9.strip() if p9 else "",
        p10,
        p11
    ])

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.button(
            "Anterior",
            on_click=anterior
        )

    with col2:

        st.button(
            "Continuar",
            on_click=siguiente_desde_pagina4,
            disabled=not encuesta_completa
        )

# ==================================
# PÁGINA 5
# ==================================

elif st.session_state.pagina == 5:

    datos_generales_ok = (
        st.session_state.grupo_puesto is not None
        and st.session_state.equipo is not None
        and (
            st.session_state.equipo != "Perú y Ecuador"
            or st.session_state.area is not None
        )
    )
    
    ocai_ok = True

    for respuestas in st.session_state.ocai.values():

        if sum(respuestas.values()) != 100:

            ocai_ok = False
            break

    comp = st.session_state.encuesta_complementaria

    complementaria_ok = all([
        comp.get("p1"),
        comp.get("p2"),
        comp.get("p3"),
        comp.get("p4"),
        comp.get("p5"),
        comp.get("p6"),
        comp.get("p7"),
        comp.get("p8"),
        comp.get("p9"),
        comp.get("p10"),
        comp.get("p11")
    ])

    st.header("Confirmación Final")

    st.info(
        "Revisa la información antes de finalizar."
    )

    st.subheader("Datos Generales")

    st.write(
        f"**Grupo de puesto:** {st.session_state.grupo_puesto}"
    )

    st.write(
        f"**Equipo:** {st.session_state.equipo}"
    )

    if st.session_state.area:

        st.write(
            f"**Área:** {st.session_state.area}"
        )

    st.subheader("Encuesta OCAI")

    if ocai_ok:
    
        st.success(
            "6 dimensiones completadas."
        )
    else:

        st.warning(
            "Hay dimensiones imcompletas o con puntos asignados incorrectamente. " \
            "Por favor, regrese a la sección de OCAI."
        )

    st.subheader("Encuesta Complementaria")

    if complementaria_ok:
        
        st.success(
            "11 preguntas completadas."
        )
    else:

        st.warning(
            "Hay preguntas incompletas. Por favor, regrese a la sección de encuesta complementaria."
        )
    
    col1, col2 = st.columns(2)

    with col1:

        st.button(
            "Anterior",
            on_click=anterior
        )

    with col2:

        finalizar = st.button(
            "Finalizar Encuesta",
            use_container_width=True
        )

    # ==================================
    # GUARDAR RESPUESTAS
    # ==================================

    if finalizar:

        if st.session_state.encuesta_enviada:

            st.warning(
                "La encuesta ya fue enviada."
            )

        else:

            try:
                
                registro = construir_registro()
                
                if not (
                    datos_generales_ok
                    and ocai_ok
                    and complementaria_ok
                ):

                    st.error(
                        "La encuesta está incompleta. No puede ser enviada."
                    )

                    st.stop()

                guardar_respuestas(
                    registro
                )

                st.session_state.encuesta_enviada = True

                st.session_state.id_encuesta = str(
                    uuid.uuid4()
                )
                
                st.session_state.pagina = 6

                st.rerun()

            except Exception as e:

                st.error(
                    f"Error al guardar: {e}"
                )


# ==================================
# PÁGINA FINAL
# ==================================

elif st.session_state.pagina == 6:

    st.success(
        "Gracias por participar de la encuesta. Puede cerrar esta ventana."
    )

    st.balloons()