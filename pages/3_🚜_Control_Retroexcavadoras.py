import streamlit as st
from datetime import date, datetime
import sys
sys.path.append('.')

from utils.database import (
    registrar_control_retro, obtener_control_retro_por_fecha,
    registrar_incidencia_retro, obtener_incidencias_retro_por_fecha,
    obtener_personal_activo, eliminar_control_retro, eliminar_incidencia_retro
)

st.set_page_config(page_title="Control Retroexcavadoras", page_icon="🚜", layout="wide")
st.title("🚜 Control de Retroexcavadoras")

# ============================================
# TABS PARA LOS DOS FORMULARIOS
# ============================================
tab1, tab2 = st.tabs(["📝 Control Retroexcavadora", "⚠️ Log Incidencias"])

# ============================================
# TAB 1: CONTROL RETROEXCAVADORA
# ============================================
with tab1:
    st.markdown("### 🚜 Registro de Control")
    
    with st.form("form_retro", clear_on_submit=True):
        col1, col2 = st.columns(2)
        
        with col1:
            fecha = st.date_input("Fecha *", value=date.today())
            operador_activo = obtener_personal_activo()
            operador_options = {
                p['nombre']: p['id'] for p in operador_activo 
                if p['tipo_trabajador'] == 'operario_maquina'
            }
            nombre_operador = st.selectbox(
                "Nombre del Operador *",
                options=list(operador_options.keys()) if operador_options else ["Sin operarios registrados"]
            )
        
        with col2:
            col_h1, col_h2 = st.columns(2)
            with col_h1:
                hora_inicio = st.time_input("Hora Inicio *", value=datetime.now().time())
            with col_h2:
                hora_final = st.time_input("Hora Final", value=datetime.now().time())
        
        col3, col4 = st.columns(2)
        
        with col3:
            foto_inicial = st.text_input("Foto Odómetro Inicial (URL/Base64)", placeholder="URL de la foto")
        
        with col4:
            foto_final = st.text_input("Foto Odómetro Final (URL/Base64)", placeholder="URL de la foto")
        
        submitted = st.form_submit_button("💾 Guardar Control", use_container_width=True)
        
        if submitted:
            if nombre_operador == "Sin operarios registrados":
                st.error("❌ No hay operarios de máquina registrados")
            else:
                try:
                    operador_id = operador_options[nombre_operador]
                    resultado = registrar_control_retro(
                        fecha=fecha,
                        operador_id=operador_id,
                        hora_inicio=hora_inicio.strftime("%H:%M:%S"),
                        hora_final=hora_final.strftime("%H:%M:%S"),
                        foto_inicial=foto_inicial,
                        foto_final=foto_final
                    )
                    if resultado:
                        st.success("✅ Control registrado exitosamente")
                        st.rerun()
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
    
    st.markdown("---")
    st.markdown("### 📋 Controles Registrados")
    
    fecha_seleccionada = st.date_input("Seleccionar Fecha", value=date.today(), key="fecha_retro")
    
    controles = obtener_control_retro_por_fecha(fecha_seleccionada)
    
    if controles:
        for control in controles:
            with st.expander(f"🚜 {control.get('personal', {}).get('nombre', 'N/A')} - {fecha_seleccionada}"):
                col1, col2 = st.columns(2)
                
                with col1:
                    st.write(f"**Hora Inicio:** {control.get('hora_inicio', 'N/A')}")
                    st.write(f"**Hora Final:** {control.get('hora_final', 'N/A')}")
                
                with col2:
                    st.write(f"**Operador:** {control.get('personal', {}).get('nombre', 'N/A')}")
                    st.write(f"**DNI:** {control.get('personal', {}).get('dni', 'N/A')}")
                
                if control.get('foto_odometro_inicial'):
                    st.write(f"**Foto Inicial:** [Ver]({control['foto_odometro_inicial']})")
                if control.get('foto_odometro_final'):
                    st.write(f"**Foto Final:** [Ver]({control['foto_odometro_final']})")
                
                if st.button("🗑️ Eliminar", key=f"del_retro_{control['id']}"):
                    if eliminar_control_retro(control['id']):
                        st.success("✅ Eliminado")
                        st.rerun()
    else:
        st.info("📭 No hay controles registrados para esta fecha")

# ============================================
# TAB 2: LOG INCIDENCIAS
# ============================================
with tab2:
    st.markdown("### ⚠️ Registrar Incidencia")
    
    with st.form("form_incidencia", clear_on_submit=True):
        col1, col2 = st.columns(2)
        
        with col1:
            fecha = st.date_input("Fecha *", value=date.today(), key="fecha_inc")
            hora_incidencia = st.time_input("Hora Incidencia *", value=datetime.now().time())
        
        with col2:
            tipo_incidencia = st.selectbox(
                "Tipo de Incidencia *",
                options=["Mecánica", "Eléctrica", "Hidráulica", "Operativa", "Seguridad", "Otra"]
            )
            descripcion = st.text_area("Descripción *", placeholder="Describa la incidencia...")
        
        foto = st.text_input("Foto (URL/Base64)", placeholder="URL de la foto de la incidencia")
        
        submitted = st.form_submit_button("💾 Registrar Incidencia", use_container_width=True)
        
        if submitted:
            if not descripcion:
                st.error("❌ La descripción es obligatoria")
            else:
                try:
                    resultado = registrar_incidencia_retro(
                        fecha=fecha,
                        hora_incidencia=hora_incidencia.strftime("%H:%M:%S"),
                        tipo_incidencia=tipo_incidencia,
                        descripcion=descripcion,
                        foto=foto
                    )
                    if resultado:
                        st.success("✅ Incidencia registrada")
                        st.rerun()
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
    
    st.markdown("---")
    st.markdown("### 📋 Incidencias Registradas")
    
    fecha_seleccionada = st.date_input("Seleccionar Fecha", value=date.today(), key="fecha_inc_list")
    
    incidencias = obtener_incidencias_retro_por_fecha(fecha_seleccionada)
    
    if incidencias:
        for inc in incidencias:
            with st.expander(f"⚠️ {inc['tipo_incidencia']} - {inc['hora_incidencia']}"):
                st.write(f"**Fecha:** {inc['fecha']}")
                st.write(f"**Hora:** {inc['hora_incidencia']}")
                st.write(f"**Tipo:** {inc['tipo_incidencia']}")
                st.write(f"**Descripción:** {inc['descripcion']}")
                
                if inc.get('foto'):
                    st.write(f"**Foto:** [Ver]({inc['foto']})")
                
                if st.button("🗑️ Eliminar", key=f"del_inc_{inc['id']}"):
                    if eliminar_incidencia_retro(inc['id']):
                        st.success("✅ Eliminado")
                        st.rerun()
    else:
        st.info("📭 No hay incidencias registradas para esta fecha")