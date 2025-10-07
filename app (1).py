import streamlit as st
import requests

# Configuración de la página
st.set_page_config(page_title="Clima en tu país", page_icon="🌤️")

st.title("🌤️ Clima en tu país")

# Lista de departamentos (puedes agregar más según tu país)
departamentos = [
    "Sonsonate", "San Salvador", "Santa Ana", "San Miguel", "La Libertad",
    "Usulután", "Chalatenango", "Cuscatlán", "La Paz", "San Vicente",
    "Ahuachapán", "Morazán", "Cabañas", "La Unión"
]

# Crear selectbox para seleccionar departamento
departamento = st.selectbox(
    "Seleccione el departamento:",
    departamentos,
    index=0  # Sonsonate como opción por defecto
)

# Tu API Key
API_KEY = "a22098263d78839b1ef7da446393a4d4"

# Botón para consultar el clima
if st.button("Ver clima", type="primary"):
    if departamento:
        # Construir la URL correctamente
        url = f"https://api.openweathermap.org/data/2.5/weather?q={departamento}&appid={API_KEY}&units=metric&lang=es"
        
        try:
            response = requests.get(url)
            
            if response.status_code == 200:
                data = response.json()
                
                # Extraer información del clima
                info = {
                    "Ciudad": data["name"],
                    "Temperatura": f"{data['main']['temp']}°C",
                    "Sensación térmica": f"{data['main']['feels_like']}°C",
                    "Humedad": f"{data['main']['humidity']}%",
                    "Descripción": data['weather'][0]['description'].title(),
                    "Velocidad del viento": f"{data['wind']['speed']} km/h",
                    "Presión": f"{data['main']['pressure']} hPa"
                }
                
                # Mostrar la información de manera organizada
                st.success("✅ Información del clima obtenida exitosamente")
                
                # Crear columnas para mejor presentación
                col1, col2 = st.columns(2)
                
                with col1:
                    st.metric("Temperatura", info["Temperatura"])
                    st.metric("Humedad", info["Humedad"])
                    st.metric("Sensación térmica", info["Sensación térmica"])
                
                with col2:
                    st.metric("Viento", info["Velocidad del viento"])
                    st.metric("Presión", info["Presión"])
                    st.write(f"**Condición:** {info['Descripción']}")
                
                # Mostrar datos completos en un expander
                with st.expander("Ver datos completos en JSON"):
                    st.json(data)
                    
            else:
                st.error("❌ No se pudo encontrar información para ese departamento")
                st.info("💡 Sugerencia: Verifica que el nombre del departamento esté correctamente escrito en inglés o intenta con una ciudad principal")
                
        except Exception as e:
            st.error(f"❌ Error al conectar con el servicio: {e}")
    else:
        st.warning("⚠️ Por favor seleccione un departamento")