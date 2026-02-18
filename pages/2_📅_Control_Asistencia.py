import streamlit as st
from datetime import date, datetime
import sys
sys.path.append('.')

from utils.database import (
    registrar_asistencia, obtener_asistencia_por_fecha,
    obtener_personal_activo, eliminar_asistencia
)

st.set_page_config(page_title="Control Asistencia", page_icon="📅", layout="wide")
st.title("📅 Control de Asistencia Diaria")

# ============================================
# FORMULARIO DE REGISTRO
# ============================================
st.markdown("### 📝 Registrar Asistencia")

with st.form("form_asistencia", clear_on_submit=True):
    col1, col2, col3 = st.columns(3)
    
    with col1:
        fecha = st.date_input("Fecha *", value=date.today())
    
    with col2:
        personal_activo = obtener_personal_activo()
        personal_options = {p['nombre']: p['id'] for p in personal_activo}
        nombre_seleccionado = st.selectbox(
            "Nombre Trabajador *",
            options=list(personal_options.keys()) if personal_options else ["Sin personal registrado"]
        )
    
    with col3:
        hora_inicio = st.time_input("Hora de Inicio *", value=datetime.now().time())
    
    col4, col5 = st.columns(2)
    
    with col4:
        incidencia = st.selectbox(
            "Incidencia/Tardanza",
            options=["Ninguna", "Tardanza", "Falta Justificada", "Falta Injustificada", "Permiso", "Vacaciones"]
        )
    
    with col5:
        descripcion = st.text_input("Descripción", placeholder="Detalle adicional (opcional)")
    
    submitted = st.form_submit_button("💾 Registrar Asistencia", use_container_width=True)
    
    if submitted:
        if nombre_seleccionado == "Sin personal registrado":
            st.error("❌ No hay personal registrado. Registre personal primero.")
        else:
            try:
                personal_id = personal_options[nombre_seleccionado]
                resultado = registrar_asistencia(
                    fecha=fecha,
                    personal_id=personal_id,
                    hora_inicio=hora_inicio.strftime("%H:%M:%S"),
                    incidencia=incidencia if incidencia != "Ninguna" else "",
                    descripcion=descripcion
                )
                if resultado:
                    st.success(f"✅ Asistencia registrada para {nombre_seleccionado}")
                    st.rerun()
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

st.markdown("---")

# ============================================
# VISUALIZAR ASISTENCIA
# ============================================
st.markdown("### 📋 Asistencia del Día")

col_date, col_refresh = st.columns([3, 1])

with col_date:
    fecha_seleccionada = st.date_input("Seleccionar Fecha", value=date.today(), key="fecha_asistencia")

with col_refresh:
    if st.button("🔄 Refrescar"):
        st.rerun()

# Obtener datos
asistencia_list = obtener_asistencia_por_fecha(fecha_seleccionada)

if asistencia_list:
    # Crear DataFrame para mostrar
    import pandas as pd
    
    datos_tabla = []
    for item in asistencia_list:
        personal = item.get('personal', {})
        datos_tabla.append({
            "ID": item['id'][:8],
            "Nombre": personal.get('nombre', 'N/A'),
            "DNI": personal.get('dni', 'N/A'),
            "Tipo": "Operario" if personal.get('tipo_trabajador') == 'operario_maquina' else "Trabajador",
            "Hora Inicio": item.get('hora_inicio', 'N/A'),
            "Incidencia": item.get('incidencia', 'N/A') or "✓",
            "Descripción": item.get('descripcion', '')[:30]
        })
    
    df = pd.DataFrame(datos_tabla)
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    # Opción para eliminar
    st.markdown("#### 🗑️ Eliminar Registro")
    eliminar_id = st.selectbox(
        "Seleccione registro a eliminar",
        options=[""] + [f"{item['id']} - {item.get('personal', {}).get('nombre', 'N/A')}" for item in asistencia_list]
    )
    
    if eliminar_id and st.button("Eliminar Seleccionado"):
        try:
            id_a_eliminar = eliminar_id.split(" - ")[0]
            if eliminar_asistencia(id_a_eliminar):
                st.success("✅ Registro eliminado")
                st.rerun()
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
else:
    st.info(f"📭 No hay registros de asistencia para el {fecha_seleccionada}")

# ============================================
# RESUMEN DEL DÍA
# ============================================
if asistencia_list:
    st.markdown("---")
    st.markdown("### 📊 Resumen del Día")
    
    col1, col2, col3 = st.columns(3)
    
    total_asistentes = len(asistencia_list)
    con_incidencia = sum(1 for item in asistencia_list if item.get('incidencia'))
    operarios = sum(1 for item in asistencia_list if item.get('personal', {}).get('tipo_trabajador') == 'operario_maquina')
    
    with col1:
        st.metric("Total Asistentes", total_asistentes)
    
    with col2:
        st.metric("Con Incidencias", con_incidencia)
    
    with col3:
        st.metric("Operarios de Máquina", operarios)