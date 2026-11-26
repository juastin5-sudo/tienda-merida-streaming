import streamlit as st

# 1. Configurar la página para que parezca un sitio web real
st.set_page_config(page_title="Mérida Streaming", page_icon="🍿", layout="centered")

# 2. Ocultar el menú superior, lateral y pie de página de Streamlit
hide_st_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            </style>
            """
st.markdown(hide_st_style, unsafe_allow_html=True)

# 3. Encabezado de la tienda
st.title("🍿 Mérida Streaming Store")
st.write("Selecciona tu cuenta y recíbela al instante con Binance, o paga en bolívares.")
st.divider()

# 4. Variables temporales para probar la interfaz (luego las leeremos de Supabase)
producto_seleccionado = None
precio_seleccionado = 0

# 5. Diseño del catálogo (Usamos columnas para que se vea como una tienda)
col1, col2 = st.columns(2)

with col1:
    st.subheader("Netflix")
    st.write("📺 1 Pantalla (Perfil Privado)")
    st.write("⏱️ 30 Días")
    st.write("**Precio:** $3.00")
    if st.button("Comprar Netflix", use_container_width=True):
        st.session_state['producto'] = "Netflix"
        st.session_state['precio'] = 3.00

with col2:
    st.subheader("Disney+")
    st.write("📺 1 Pantalla (Perfil Privado)")
    st.write("⏱️ 30 Días")
    st.write("**Precio:** $2.00")
    if st.button("Comprar Disney+", use_container_width=True):
        st.session_state['producto'] = "Disney+"
        st.session_state['precio'] = 2.00

# 6. Mostrar opciones de pago SOLO si el cliente seleccionó un producto
if 'producto' in st.session_state:
    st.divider()
    st.subheader(f"💳 Completar compra: {st.session_state['producto']}")
    st.write(f"Total a pagar: **${st.session_state['precio']}**")
    
    # Creamos dos pestañas para separar la experiencia de pago
    tab1, tab2 = st.tabs(["⚡ Binance (Entrega Inmediata)", "⏳ Pago Móvil (2 a 12 horas)"])
    
    with tab1:
        st.info("La API de Binance validará tu pago y te entregaremos el correo y clave al instante.")
        st.write("**1. Envía el pago a este Binance Pay ID:** `123456789`")
        st.write("**2. Reporta tu pago:**")
        
        correo_cliente = st.text_input("Tu Correo Electrónico (Allí enviaremos los datos)", key="correo_binance")
        ref_binance = st.text_input("Order ID de Binance (Número de referencia)", key="ref_binance")
        
        if st.button("Verificar Pago y Recibir Cuenta", type="primary"):
            # Aquí irá el código de la API de Binance y Supabase
            st.success(f"Buscando el Order ID {ref_binance} en Binance... (Por programar)")

    with tab2:
        st.warning("La validación por transferencia es manual. Enviaremos la cuenta a tu correo en un lapso de 2 a 12 horas.")
        st.write("**1. Transfiere los bolívares a:** BDV - CI: 12.345.678 - Telf: 0414-1234567")
        st.write("**2. Reporta tu pago:**")
        
        correo_manual = st.text_input("Tu Correo Electrónico", key="correo_manual")
        ref_pagomovil = st.text_input("Referencia del Pago Móvil (Últimos 4 o 6 números)", key="ref_manual")
        
        if st.button("Enviar Reporte de Pago"):
            # Aquí irá el código para guardar el pedido pendiente en Supabase
            st.success("Reporte enviado. Lo validaremos pronto. (Por programar)")
