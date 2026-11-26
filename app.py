import streamlit as st

# 1. Configuración de página
st.set_page_config(page_title="Mérida Streaming", page_icon="🍿", layout="centered")

# 2. CSS Avanzado para darle look de E-commerce
st.markdown("""
<style>
    /* Ocultar elementos de Streamlit */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Diseño de las tarjetas de producto */
    .card {
        background-color: #1E2028;
        border-radius: 15px;
        padding: 25px 20px;
        text-align: center;
        border: 1px solid #2D303E;
        box-shadow: 0 8px 16px rgba(0,0,0,0.2);
        margin-bottom: 10px;
        transition: transform 0.2s;
    }
    .card:hover {
        transform: translateY(-5px);
        border-color: #4F46E5;
    }
    
    /* Logos y tipografía */
    .logo-img {
        height: 45px;
        margin-bottom: 15px;
    }
    .service-title {
        color: #FFFFFF;
        font-size: 22px;
        font-weight: 700;
        margin: 0 0 15px 0;
    }
    .features {
        color: #9CA3AF;
        font-size: 14px;
        line-height: 1.8;
        text-align: left;
        display: inline-block;
    }
    .price {
        font-size: 32px;
        font-weight: 800;
        color: #10B981; /* Verde llamativo */
        margin: 20px 0 5px 0;
    }
    
    /* Estilo para los botones nativos de Streamlit */
    div.stButton > button:first-child {
        background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px;
        font-weight: 600;
        font-size: 16px;
        transition: all 0.3s ease;
    }
    div.stButton > button:first-child:hover {
        box-shadow: 0 0 15px rgba(124, 58, 237, 0.5);
        border: none;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# 3. Encabezado estilizado
st.markdown("<h1 style='text-align: center; color: white;'>🍿 Mérida Streaming Store</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #9CA3AF; margin-bottom: 40px;'>Entrega inmediata con Binance o paga en Bolívares.</p>", unsafe_allow_html=True)

# 4. Catálogo con tarjetas HTML + Botones de Python
col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown("""
    <div class="card">
        <img src="https://upload.wikimedia.org/wikipedia/commons/0/08/Netflix_2015_logo.svg" class="logo-img">
        <div class="features">
            ✓ 1 Pantalla (Perfil Privado)<br>
            ✓ 30 Días de servicio<br>
            ✓ Pin de seguridad
        </div>
        <div class="price">$3.00</div>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("Comprar Netflix", use_container_width=True):
        st.session_state['producto'] = "Netflix"
        st.session_state['precio'] = 3.00

with col2:
    st.markdown("""
    <div class="card">
        <img src="https://upload.wikimedia.org/wikipedia/commons/3/3e/Disney%2B_logo.svg" class="logo-img" style="filter: brightness(0) invert(1);">
        <div class="features">
            ✓ 1 Pantalla (Perfil Privado)<br>
            ✓ 30 Días de servicio<br>
            ✓ Catálogo completo
        </div>
        <div class="price">$2.00</div>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("Comprar Disney+", use_container_width=True):
        st.session_state['producto'] = "Disney+"
        st.session_state['precio'] = 2.00

# 5. Zona de Pago
if 'producto' in st.session_state:
    st.divider()
    st.subheader(f"💳 Completar compra: {st.session_state['producto']}")
    st.write(f"Total a pagar: **${st.session_state['precio']}**")
    
    tab1, tab2 = st.tabs(["⚡ Binance (Inmediato)", "⏳ Pago Móvil (Manual)"])
    
    with tab1:
        st.info("La API de Binance validará tu pago y te entregaremos el correo y clave al instante.")
        st.write("**1. Envía el pago a este Binance Pay ID:** `123456789`")
        correo_cliente = st.text_input("Tu Correo Electrónico", key="correo_bin")
        ref_binance = st.text_input("Order ID de Binance", key="ref_bin")
        if st.button("Verificar Pago y Recibir Cuenta", type="primary"):
            st.success("Conectando con API de Binance...")

    with tab2:
        st.warning("La validación por transferencia es manual. Enviaremos la cuenta en un lapso de 2 a 12 horas.")
        st.write("**1. Transfiere a:** BDV - CI: 12.345.678 - Telf: 0414-1234567")
        correo_manual = st.text_input("Tu Correo Electrónico", key="correo_man")
        ref_pagomovil = st.text_input("Referencia del Pago Móvil", key="ref_man")
        if st.button("Enviar Reporte de Pago"):
            st.success("Reporte guardado en Supabase.")
