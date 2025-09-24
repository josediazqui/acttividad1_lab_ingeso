import streamlit as st
from backend import nivel_de_agua

# Título y subtítulo
st.title("Nivel de agua de un tanque")
st.subheader("Por favor, completa los datos")

# Entradas de texto
nombre = st.text_input("Identificar numero del tanque")

# Entrada numérica
caudal = st.number_input("Caudal", min_value=0, max_value=200)
altura = st.number_input("Altura", min_value=0, max_value=220)
tiempo = st.number_input("Tiempo", min_value=0, max_value=18000)
volumen_inicial = st.number_input("Volumen inicial", min_value=0, max_value=10000)
radio_tanque = st.number_input("Radio del tanque", min_value=0, max_value=220)

# Casilla de verificación
acepta = st.checkbox("Acepto los términos y condiciones")

# Botón para procesar
if st.button("Enviar"):
    if nombre and caudal and altura and tiempo and volumen_inicial and radio_tanque and acepta:
         st.success(f"Datos enviados con éxito, {nombre}!")
         st.write(f"Caudal: {caudal}")
         st.write(f"Altura: {altura}")
         st.write(f"Tiempo: {tiempo}")
         st.write(f"Volumen inicial: {volumen_inicial}")
         st.write(f"Radio del tanque: {radio_tanque}")
    else:
         st.warning("Por favor, completa todos los campos obligatorios.")
st.write(f"Resultado del nivel de agua del tanque es: {nivel_de_agua(caudal,altura,tiempo,volumen_inicial, radio_tanque)}")
