import streamlit as st
from datetime import date, datetime
import sys
sys.path.append('.')

from utils.database import (
    registrar_control_excavacion, obtener_excavacion_por_fecha,
    registrar_control_pegado, obtener_pegado_por_fecha,
    eliminar_excavacion, eliminar_pegado
)

st.set_page_config(page_title="Control Calidad", page_icon="✅", layout="wide")
st.title("✅ Control de Calidad")

# ============================================
# TABS PARA LOS DOS FORMULARIOS
# ============================================
tab1, tab2 = st.tabs(["⛏️ Control Excavación", "🔧 Control Pegado Tubería"])

# ============================================
# TAB 1: CONTROL EXCAVACIÓN
# ============================================
with tab1:
    st.markdown("### ⛏️ Registro de Excavación")
    
    with st.form("form_excavacion", clear_on_submit=True):
        col1, col2 = st.columns(2)
        
        with col1:
            fecha = st.date_input("Fecha *", value=date.today(), key="fecha_exc")
            hora = st.time_input("Hora *", value=datetime.now().time())
            profundidad = st.number_input("Profundidad (metros) *", min_value=0.0, step=0.01)
        
        with col2:
            metros_excavados = st.number_input("Metros Excavados *", min_value=0.0, step=0.01)
            descripcion = st.text_area("Descripción", placeholder="Detalles del trabajo...")
            foto = st.text_input("Foto (URL/Base64)", placeholder="URL de la foto")
        
        submitted = st.form_submit_button("💾 Guardar Control", use_container_width=True)
        
        if submitted:
            try:
                resultado = registrar_control_excavacion(
                    fecha=fecha,
                    hora=hora.strftime("%H:%M:%S"),
                    profundidad=profundidad,
                    metros_excavados=metros_excavados,
                    descripcion=descripcion,
                    foto=foto
                )
                if resultado:
                    st.success("✅ Control de excavación registrado")
                    st.rerun()
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
    
    st.markdown("---")
    st.markdown("### 📋 Controles de Excavación")
    
    fecha_seleccionada = st.date_input("Seleccionar Fecha", value=date.today(), key="fecha_exc_list")
    
    excavaciones = obtener_excavacion_por_fecha(fecha_seleccionada)
    
    if excavaciones:
        import pandas as pd
        
        datos = []
        for exc in excavaciones:
            datos.append({
                "Hora": exc.get('hora', 'N/A'),
                "Profundidad (m)": f"{exc.get('profundidad', 0):.2f}",
                "Metros": f"{exc.get('metros_excavados', 0):.2f}",
                "Descripción": (exc.get('descripcion', '') or '')[:40],
                "ID": exc['id']
            })
        
        df = pd.DataFrame(datos)
        st.dataframe(df, use_container_width=True, hide_index=True)
        
        # Eliminar
        eliminar_id = st.selectbox(
            "Eliminar registro",
            options=[""] + [f"{d['ID']} - {d['Hora']}" for d in datos]
        )
        
        if eliminar_id and st.button("Eliminar"):
            id_a_eliminar = eliminar_id.split(" - ")[0]
            if eliminar_excavacion(id_a_eliminar):
                st.success("✅ Eliminado")
                st.rerun()
        
        # Total
        total_metros = sum(exc.get('metros_excavados', 0) for exc in excavaciones)
        st.metric("Total Metros Excavados", f"{total_metros:.2f} m")
    else:
        st.info("📭 No hay registros de excavación para esta fecha")

# ============================================
# TAB 2: CONTROL PEGADO TUBERÍA
# ============================================
with tab2:
    st.markdown("### 🔧 Registro de Pegado de Tubería")
    
    with st.form("form_pegado", clear_on_submit=True):
        col1, col2 = st.columns(2)
        
        with col1:
            fecha = st.date_input("Fecha *", value=date.today(), key="fecha_peg")
            hora = st.time_input("Hora *", value=datetime.now().time())
            tubos_pegados = st.number_input("Tubos Pegados *", min_value=0, step=1)
        
        with col2:
            descripcion = st.text_area("Descripción", placeholder="Detalles del trabajo...")
            foto = st.text_input("Foto (URL/Base64)", placeholder="URL de la foto")
        
        submitted = st.form_submit_button("💾 Guardar Control", use_container_width=True)
        
        if submitted:
            try:
                resultado = registrar_control_pegado(
                    fecha=fecha,
                    hora=hora.strftime("%H:%M:%S"),
                    tubos_pegados=tubos_pegados,
                    descripcion=descripcion,
                    foto=foto
                )
                if resultado:
                    st.success("✅ Control de pegado registrado")
                    st.rerun()
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
    
    st.markdown("---")
    st.markdown("### 📋 Controles de Pegado")
    
    fecha_seleccionada = st.date_input("Seleccionar Fecha", value=date.today(), key="fecha_peg_list")
    
    pegados = obtener_pegado_por_fecha(fecha_seleccionada)
    
    if pegados:
        import pandas as pd
        
        datos = []
        for peg in pegados:
            datos.append({
                "Hora": peg.get('hora', 'N/A'),
                "Tubos": peg.get('tubos_pegados', 0),
                "Descripción": (peg.get('descripcion', '') or '')[:50],
                "ID": peg['id']
            })
        
        df = pd.DataFrame(datos)
        st.dataframe(df, use_container_width=True, hide_index=True)
        
        # Eliminar
        eliminar_id = st.selectbox(
            "Eliminar registro",
            options=[""] + [f"{d['ID']} - {d['Hora']}" for d in datos]
        )
        
        if eliminar_id and st.button("Eliminar"):
            id_a_eliminar = eliminar_id.split(" - ")[0]
            if eliminar_pegado(id_a_eliminar):
                st.success("✅ Eliminado")
                st.rerun()
        
        # Total
        total_tubos = sum(peg.get('tubos_pegados', 0) for peg in pegados)
        st.metric("Total Tubos Pegados", total_tubos)
    else:
        st.info("📭 No hay registros de pegado para esta fecha")