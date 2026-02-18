import streamlit as st
from datetime import date, timedelta
import sys
sys.path.append('.')

from utils.database import (
    obtener_asistencia_por_fecha, obtener_excavacion_por_fecha,
    obtener_pegado_por_fecha, obtener_excavacion_rango,
    obtener_pegado_rango
)
from utils.pdf_generator import generar_reporte_pdf

st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")
st.title("📊 Dashboard de Operaciones")

# ============================================
# SELECCIÓN DE FECHA
# ============================================
st.markdown("### 📅 Seleccionar Fecha")

col1, col2, col3 = st.columns([2, 2, 1])

with col1:
    fecha_seleccionada = st.date_input("Fecha del Reporte", value=date.today())

with col2:
    # Opción de rango para estadísticas
    fecha_inicio = st.date_input("Desde", value=date.today() - timedelta(days=7))
    fecha_fin = st.date_input("Hasta", value=date.today())

with col3:
    st.write("")  # Spacer
    st.write("")  # Spacer

# ============================================
# OBTENER DATOS DE LA FECHA SELECCIONADA
# ============================================
asistencia = obtener_asistencia_por_fecha(fecha_seleccionada)
excavacion = obtener_excavacion_por_fecha(fecha_seleccionada)
pegado = obtener_pegado_por_fecha(fecha_seleccionada)

# ============================================
# MÉTRICAS PRINCIPALES
# ============================================
st.markdown("### 📈 Métricas del Día")

col1, col2, col3, col4 = st.columns(4)

total_asistencia = len(asistencia)
total_metros = sum(item.get('metros_excavados', 0) for item in excavacion) if excavacion else 0
total_tubos = sum(item.get('tubos_pegados', 0) for item in pegado) if pegado else 0
con_incidencias = sum(1 for item in asistencia if item.get('incidencia'))

with col1:
    st.metric("👥 Personal Asistente", total_asistencia)

with col2:
    st.metric("⛏️ Metros Excavados", f"{total_metros:.2f} m")

with col3:
    st.metric("🔧 Tubos Pegados", total_tubos)

with col4:
    st.metric("⚠️ Incidencias", con_incidencias)

st.markdown("---")

# ============================================
# DETALLE DE ASISTENCIA
# ============================================
st.markdown("### 📋 Detalle de Asistencia")

if asistencia:
    import pandas as pd
    
    datos_asistencia = []
    for item in asistencia:
        personal = item.get('personal', {})
        datos_asistencia.append({
            "Nombre": personal.get('nombre', 'N/A'),
            "DNI": personal.get('dni', 'N/A'),
            "Hora Inicio": item.get('hora_inicio', 'N/A'),
            "Incidencia": item.get('incidencia', 'N/A') or "✓"
        })
    
    df_asistencia = pd.DataFrame(datos_asistencia)
    st.dataframe(df_asistencia, use_container_width=True, hide_index=True)
else:
    st.info("📭 No hay registros de asistencia")

# ============================================
# DETALLE DE EXCAVACIÓN
# ============================================
st.markdown("### ⛏️ Detalle de Excavación")

if excavacion:
    datos_excavacion = []
    for item in excavacion:
        datos_excavacion.append({
            "Hora": item.get('hora', 'N/A'),
            "Profundidad (m)": f"{item.get('profundidad', 0):.2f}",
            "Metros": f"{item.get('metros_excavados', 0):.2f}",
            "Descripción": (item.get('descripcion', '') or '')[:40]
        })
    
    df_excavacion = pd.DataFrame(datos_excavacion)
    st.dataframe(df_excavacion, use_container_width=True, hide_index=True)
    
    # Gráfico
    if len(excavacion) > 1:
        st.markdown("#### 📊 Metros por Hora")
        chart_data = pd.DataFrame({
            "Hora": [item.get('hora', '') for item in excavacion],
            "Metros": [item.get('metros_excavados', 0) for item in excavacion]
        })
        st.bar_chart(chart_data.set_index("Hora"))
else:
    st.info("📭 No hay registros de excavación")

# ============================================
# DETALLE DE PEGADO
# ============================================
st.markdown("### 🔧 Detalle de Pegado de Tubería")

if pegado:
    datos_pegado = []
    for item in pegado:
        datos_pegado.append({
            "Hora": item.get('hora', 'N/A'),
            "Tubos Pegados": item.get('tubos_pegados', 0),
            "Descripción": (item.get('descripcion', '') or '')[:50]
        })
    
    df_pegado = pd.DataFrame(datos_pegado)
    st.dataframe(df_pegado, use_container_width=True, hide_index=True)
    
    # Gráfico
    if len(pegado) > 1:
        st.markdown("#### 📊 Tubos por Hora")
        chart_data = pd.DataFrame({
            "Hora": [item.get('hora', '') for item in pegado],
            "Tubos": [item.get('tubos_pegados', 0) for item in pegado]
        })
        st.bar_chart(chart_data.set_index("Hora"))
else:
    st.info("📭 No hay registros de pegado")

# ============================================
# ESTADÍSTICAS DE RANGO
# ============================================
st.markdown("---")
st.markdown("### 📊 Estadísticas del Período")

excavacion_rango = obtener_excavacion_rango(fecha_inicio, fecha_fin)
pegado_rango = obtener_pegado_rango(fecha_inicio, fecha_fin)

total_metros_rango = sum(item.get('metros_excavados', 0) for item in excavacion_rango)
total_tubos_rango = sum(item.get('tubos_pegados', 0) for item in pegado_rango)

col1, col2 = st.columns(2)

with col1:
    st.metric(
        f"Total Metros ({fecha_inicio} a {fecha_fin})",
        f"{total_metros_rango:.2f} m"
    )

with col2:
    st.metric(
        f"Total Tubos ({fecha_inicio} a {fecha_fin})",
        total_tubos_rango
    )

# ============================================
# GENERAR PDF
# ============================================
st.markdown("---")
st.markdown("### 📄 Generar Reporte PDF")

col_pdf1, col_pdf2 = st.columns([3, 1])

with col_pdf1:
    st.info(f"El reporte incluirá: Asistencia, Metros Excavados y Tubos Pegados del {fecha_seleccionada}")

with col_pdf2:
    if st.button("📥 Descargar PDF", use_container_width=True):
        try:
            pdf_bytes = generar_reporte_pdf(fecha_seleccionada, asistencia, excavacion, pegado)
            
            st.download_button(
                label="💾 Descargar Reporte",
                data=pdf_bytes,
                file_name=f"reporte_operaciones_{fecha_seleccionada}.pdf",
                mime="application/pdf",
                use_container_width=True
            )
            st.success("✅ PDF generado exitosamente")
        except Exception as e:
            st.error(f"❌ Error al generar PDF: {str(e)}")

# ============================================
# GRÁFICOS DE TENDENCIA (OPCIONAL)
# ============================================
st.markdown("---")
st.markdown("### 📈 Tendencias Semanales")

try:
    import plotly.graph_objects as go
    from datetime import timedelta
    
    # Datos de los últimos 7 días
    dias = [(fecha_fin - timedelta(days=i)) for i in range(6, -1, -1)]
    
    metros_dia = []
    tubos_dia = []
    
    for dia in dias:
        exc_dia = obtener_excavacion_por_fecha(dia)
        peg_dia = obtener_pegado_por_fecha(dia)
        
        metros_dia.append(sum(item.get('metros_excavados', 0) for item in exc_dia))
        tubos_dia.append(sum(item.get('tubos_pegados', 0) for item in peg_dia))
    
    # Crear gráfico
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=[d.strftime('%d/%m') for d in dias],
        y=metros_dia,
        name='Metros Excavados',
        line=dict(color='blue', width=3)
    ))
    
    fig.add_trace(go.Scatter(
        x=[d.strftime('%d/%m') for d in dias],
        y=tubos_dia,
        name='Tubos Pegados',
        line=dict(color='green', width=3),
        yaxis='y2'
    ))
    
    fig.update_layout(
        title='Tendencia Semanal',
        xaxis_title='Fecha',
        yaxis_title='Metros',
        yaxis2=dict(title='Tubos', overlaying='y', side='right'),
        legend=dict(x=0, y=1.1, orientation='h'),
        height=400
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
except Exception as e:
    st.warning(f"⚠️ No se pudieron cargar los gráficos: {str(e)}")