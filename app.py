import streamlit as st


# Título y subtítulo
st.title("Nivel de agua de un tanque")
st.subheader("Simulador de nivel de agua en un tanque con válvula de vaciado")

# Entrada de texto para identificación del tanque
nombre = st.text_input("Identificar número del tanque")

# Entrada numérica para parámetros de simulación
caudal = st.number_input("Caudal (L/s)", min_value=0, max_value=200, value=10)
altura = st.number_input("Altura del tanque (m)", min_value=0, max_value=220, value=10)
tiempo = st.number_input("Tiempo (segundos)", min_value=0, max_value=18000, value=1000)
volumen_inicial = st.number_input("Volumen inicial (L)", min_value=0, max_value=10000, value=1000)
radio_tanque = st.number_input("Radio del tanque (m)", min_value=0, max_value=220, value=5)

# Configuración de la capacidad máxima y umbral de seguridad
capacidad_maxima = st.number_input("Capacidad máxima del tanque (L)", min_value=0, max_value=20000, value=10000)
umbral_seguridad = st.number_input("Umbral de seguridad para válvula (L)", min_value=0, max_value=capacidad_maxima, value=8000)

# Slider para simular el nivel de agua
nivel_slider = st.slider("Nivel actual de agua (L)", 0, capacidad_maxima, int(volumen_inicial))

# Simulación de caudal (agua entrando o saliendo)
st.write(f"Nivel de agua calculado: {nivel_de_agua(caudal, altura, tiempo, volumen_inicial, radio_tanque):.2f} L")

# Lógica para la válvula de vaciado
if nivel_slider > umbral_seguridad:
    st.warning("¡ALERTA! El nivel de agua ha superado el umbral de seguridad. Se activa la válvula de vaciado.")
    estado_valvula = "Abierta"
else:
    st.success("El nivel de agua está dentro del rango seguro. La válvula está cerrada.")
    estado_valvula = "Cerrada"

# Mostrar el estado de la válvula de vaciado y el nivel de agua
st.write(f"Nivel actual de agua: {nivel_slider} L")
st.write(f"Estado de la válvula de vaciado: {estado_valvula}")

# Botón para hacer una medición y activar la válvula
if st.button("Realizar medición y activar válvula si es necesario"):
    if nivel_slider > umbral_seguridad:
        st.write("Válvula de vaciado activada automáticamente.")
    else:
        st.write("Válvula de vaciado no necesaria.")

# Casilla de verificación para aceptación de términos
acepta = st.checkbox("Acepto los términos y condiciones")

# Botón para enviar datos
if st.button("Enviar"):
    if nombre and caudal and altura and tiempo and volumen_inicial and radio_tanque and acepta:
        st.success(f"Datos enviados con éxito, {nombre}!")
        st.write(f"Caudal: {caudal} L/s")
        st.write(f"Altura: {altura} m")
        st.write(f"Tiempo: {tiempo} seg")
        st.write(f"Volumen inicial: {volumen_inicial} L")
        st.write(f"Radio del tanque: {radio_tanque} m")
        st.write(f"Capacidad máxima: {capacidad_maxima} L")
        st.write(f"Umbral de seguridad: {umbral_seguridad} L")
    else:
        st.warning("Por favor, completa todos los campos obligatorios.")


