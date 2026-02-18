import streamlit as st

# Configuración de la página
st.set_page_config(
    page_title="Control Operaciones",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Título principal
st.title("🏗️ Control Operaciones")
st.markdown("---")

# Introducción
st.markdown("""
### Bienvenido al Sistema de Control de Operaciones

Este sistema permite gestionar:
- 👥 **Registro de Personal** - Gestión completa del personal
- 📅 **Control de Asistencia** - Registro diario de asistencia
- 🚜 **Control de Retroexcavadoras** - Monitoreo de maquinaria
- ✅ **Control de Calidad** - Excavación y pegado de tubería
- 📊 **Dashboard** - Reportes y estadísticas

Seleccione una opción en el menú lateral para comenzar.
""")

# Información de contacto
st.sidebar.markdown("---")
st.sidebar.markdown("### ℹ️ Información")
st.sidebar.info("""
**Versión:** 1.0.0  
**Desarrollado con:** Streamlit + Supabase  
**Soporte:** soporte@controloperaciones.com
""")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray;'>"
    "© 2025 Control Operaciones - Todos los derechos reservados"
    "</div>",
    unsafe_allow_html=True
)