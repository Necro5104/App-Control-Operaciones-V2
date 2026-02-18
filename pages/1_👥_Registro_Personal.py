import streamlit as st
import sys
sys.path.append('.')

from utils.database import (
    crear_personal, obtener_todos_personal, obtener_personal_por_id,
    actualizar_personal, eliminar_personal
)

st.set_page_config(page_title="Registro Personal", page_icon="👥", layout="wide")
st.title("👥 Registro de Personal")

# ============================================
# INICIALIZAR SESSION STATE
# ============================================
if 'edit_mode' not in st.session_state:
    st.session_state.edit_mode = False
if 'edit_id' not in st.session_state:
    st.session_state.edit_id = None

# ============================================
# FORMULARIO DE REGISTRO
# ============================================
st.markdown("### 📝 Nuevo Registro")

with st.form("form_personal", clear_on_submit=True):
    col1, col2 = st.columns(2)
    
    with col1:
        nombre = st.text_input("Nombre Completo *", placeholder="Ej: Juan Pérez")
        dni = st.text_input("DNI *", placeholder="Ej: 12345678", max_chars=20)
    
    with col2:
        telefono = st.text_input("Teléfono", placeholder="Ej: 987654321")
        tipo_trabajador = st.selectbox(
            "Tipo de Trabajador *",
            options=["trabajador", "operario_maquina"],
            format_func=lambda x: "Trabajador General" if x == "trabajador" else "Operario de Máquina"
        )
    
    submitted = st.form_submit_button("💾 Guardar Registro", use_container_width=True)
    
    if submitted:
        if not nombre or not dni or not tipo_trabajador:
            st.error("❌ Por favor complete los campos obligatorios (*)")
        else:
            try:
                resultado = crear_personal(nombre, dni, telefono, tipo_trabajador)
                if resultado:
                    st.success(f"✅ Personal registrado exitosamente: {nombre}")
                    st.rerun()
                else:
                    st.error("❌ Error al registrar el personal")
            except Exception as e:
                if "duplicate" in str(e).lower() or "unique" in str(e).lower():
                    st.error("❌ El DNI ya está registrado")
                else:
                    st.error(f"❌ Error: {str(e)}")

st.markdown("---")

# ============================================
# VISUALIZAR REGISTROS
# ============================================
st.markdown("### 📋 Personal Registrado")

# Botón para refrescar
col_refresh, col_search = st.columns([1, 3])
with col_refresh:
    if st.button("🔄 Refrescar"):
        st.rerun()

with col_search:
    search_term = st.text_input("🔍 Buscar por nombre o DNI", placeholder="Escriba para buscar...")

# Obtener datos
personal_list = obtener_todos_personal()

if search_term:
    personal_list = [
        p for p in personal_list 
        if search_term.lower() in p['nombre'].lower() or search_term in p['dni']
    ]

if personal_list:
    # Mostrar en tabla
    for i, personal in enumerate(personal_list):
        with st.expander(f"👤 {personal['nombre']} - {personal['dni']}", expanded=False):
            col1, col2, col3 = st.columns([3, 2, 2])
            
            with col1:
                st.write(f"**Nombre:** {personal['nombre']}")
                st.write(f"**DNI:** {personal['dni']}")
            
            with col2:
                st.write(f"**Teléfono:** {personal['telefono'] or 'N/A'}")
                st.write(f"**Tipo:** {'Operario de Máquina' if personal['tipo_trabajador'] == 'operario_maquina' else 'Trabajador General'}")
            
            with col3:
                estado = "✅ Activo" if personal['estado'] else "❌ Inactivo"
                st.write(f"**Estado:** {estado}")
            
            # Botones de acción
            col_btn1, col_btn2 = st.columns(2)
            
            with col_btn1:
                if st.button("✏️ Editar", key=f"edit_{personal['id']}"):
                    st.session_state.edit_mode = True
                    st.session_state.edit_id = personal['id']
                    st.rerun()
            
            with col_btn2:
                if st.button("🗑️ Eliminar", key=f"delete_{personal['id']}", type="secondary"):
                    try:
                        if eliminar_personal(personal['id']):
                            st.success("✅ Registro eliminado")
                            st.rerun()
                        else:
                            st.error("❌ Error al eliminar")
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
else:
    st.info("📭 No hay personal registrado")

# ============================================
# MODO EDICIÓN
# ============================================
if st.session_state.edit_mode and st.session_state.edit_id:
    st.markdown("---")
    st.markdown("### ✏️ Editar Registro")
    
    personal_data = obtener_personal_por_id(st.session_state.edit_id)
    
    if personal_data:
        with st.form("form_edit_personal"):
            col1, col2 = st.columns(2)
            
            with col1:
                edit_nombre = st.text_input("Nombre Completo *", value=personal_data['nombre'])
                edit_dni = st.text_input("DNI *", value=personal_data['dni'])
            
            with col2:
                edit_telefono = st.text_input("Teléfono", value=personal_data['telefono'] or '')
                edit_tipo = st.selectbox(
                    "Tipo de Trabajador *",
                    options=["trabajador", "operario_maquina"],
                    index=0 if personal_data['tipo_trabajador'] == "trabajador" else 1
                )
            
            col_btn1, col_btn2 = st.columns(2)
            
            with col_btn1:
                submitted_edit = st.form_submit_button("💾 Actualizar", use_container_width=True)
            
            with col_btn2:
                cancel_edit = st.form_submit_button("❌ Cancelar", use_container_width=True)
            
            if submitted_edit:
                if not edit_nombre or not edit_dni:
                    st.error("❌ Complete los campos obligatorios")
                else:
                    try:
                        resultado = actualizar_personal(
                            st.session_state.edit_id,
                            edit_nombre, edit_dni, edit_telefono, edit_tipo
                        )
                        if resultado:
                            st.success("✅ Registro actualizado")
                            st.session_state.edit_mode = False
                            st.session_state.edit_id = None
                            st.rerun()
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
            
            if cancel_edit:
                st.session_state.edit_mode = False
                st.session_state.edit_id = None
                st.rerun()