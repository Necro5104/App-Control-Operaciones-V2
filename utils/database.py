import streamlit as st
from supabase import create_client, Client
from datetime import datetime, date
from typing import List, Dict, Any, Optional
import uuid

@st.cache_resource
def init_supabase() -> Client:
    """Inicializar cliente de Supabase"""
    url = st.secrets["supabase"]["url"]
    key = st.secrets["supabase"]["key"]
    return create_client(url, key)

def get_supabase_client() -> Client:
    """Obtener cliente de Supabase"""
    return init_supabase()

# ============================================
# PERSONAL
# ============================================
def crear_personal(nombre: str, dni: str, telefono: str, tipo_trabajador: str) -> Dict:
    """Crear nuevo registro de personal"""
    supabase = get_supabase_client()
    data = {
        "nombre": nombre,
        "dni": dni,
        "telefono": telefono,
        "tipo_trabajador": tipo_trabajador,
        "estado": True
    }
    response = supabase.table("personal").insert(data).execute()
    return response.data[0] if response.data else None

def obtener_todos_personal() -> List[Dict]:
    """Obtener todo el personal"""
    supabase = get_supabase_client()
    response = supabase.table("personal").select("*").order("nombre").execute()
    return response.data if response.data else []

def obtener_personal_por_id(personal_id: str) -> Optional[Dict]:
    """Obtener personal por ID"""
    supabase = get_supabase_client()
    response = supabase.table("personal").select("*").eq("id", personal_id).execute()
    return response.data[0] if response.data else None

def actualizar_personal(personal_id: str, nombre: str, dni: str, telefono: str, tipo_trabajador: str) -> Dict:
    """Actualizar registro de personal"""
    supabase = get_supabase_client()
    data = {
        "nombre": nombre,
        "dni": dni,
        "telefono": telefono,
        "tipo_trabajador": tipo_trabajador
    }
    response = supabase.table("personal").update(data).eq("id", personal_id).execute()
    return response.data[0] if response.data else None

def eliminar_personal(personal_id: str) -> bool:
    """Eliminar registro de personal (soft delete)"""
    supabase = get_supabase_client()
    response = supabase.table("personal").update({"estado": False}).eq("id", personal_id).execute()
    return response.data is not None

def obtener_personal_activo() -> List[Dict]:
    """Obtener personal activo"""
    supabase = get_supabase_client()
    response = supabase.table("personal").select("*").eq("estado", True).order("nombre").execute()
    return response.data if response.data else []

# ============================================
# ASISTENCIA
# ============================================
def registrar_asistencia(fecha: date, personal_id: str, hora_inicio: str, 
                        incidencia: str, descripcion: str) -> Dict:
    """Registrar asistencia diaria"""
    supabase = get_supabase_client()
    data = {
        "fecha": fecha.isoformat(),
        "personal_id": personal_id,
        "hora_inicio": hora_inicio,
        "incidencia": incidencia,
        "descripcion": descripcion
    }
    response = supabase.table("asistencia").insert(data).execute()
    return response.data[0] if response.data else None

def obtener_asistencia_por_fecha(fecha: date) -> List[Dict]:
    """Obtener asistencia por fecha"""
    supabase = get_supabase_client()
    response = supabase.table("asistencia").select("""
        *,
        personal (
            nombre,
            dni,
            tipo_trabajador
        )
    """).eq("fecha", fecha.isoformat()).order("hora_inicio").execute()
    return response.data if response.data else []

def obtener_asistencia_rango(fecha_inicio: date, fecha_fin: date) -> List[Dict]:
    """Obtener asistencia en rango de fechas"""
    supabase = get_supabase_client()
    response = supabase.table("asistencia").select("""
        *,
        personal (
            nombre,
            dni
        )
    """).gte("fecha", fecha_inicio.isoformat()).lte("fecha", fecha_fin.isoformat()).execute()
    return response.data if response.data else []

def eliminar_asistencia(asistencia_id: str) -> bool:
    """Eliminar registro de asistencia"""
    supabase = get_supabase_client()
    response = supabase.table("asistencia").delete().eq("id", asistencia_id).execute()
    return response.data is not None

# ============================================
# CONTROL RETROEXCAVADORA
# ============================================
def registrar_control_retro(fecha: date, operador_id: str, hora_inicio: str, 
                           hora_final: str, foto_inicial: str, foto_final: str) -> Dict:
    """Registrar control de retroexcavadora"""
    supabase = get_supabase_client()
    data = {
        "fecha": fecha.isoformat(),
        "operador_id": operador_id,
        "hora_inicio": hora_inicio,
        "hora_final": hora_final,
        "foto_odometro_inicial": foto_inicial,
        "foto_odometro_final": foto_final
    }
    response = supabase.table("control_retroexcavadora").insert(data).execute()
    return response.data[0] if response.data else None

def obtener_control_retro_por_fecha(fecha: date) -> List[Dict]:
    """Obtener control de retroexcavadora por fecha"""
    supabase = get_supabase_client()
    response = supabase.table("control_retroexcavadora").select("""
        *,
        personal (
            nombre,
            dni
        )
    """).eq("fecha", fecha.isoformat()).order("hora_inicio").execute()
    return response.data if response.data else []

def eliminar_control_retro(retro_id: str) -> bool:
    """Eliminar control de retroexcavadora"""
    supabase = get_supabase_client()
    response = supabase.table("control_retroexcavadora").delete().eq("id", retro_id).execute()
    return response.data is not None

# ============================================
# LOG INCIDENCIA RETRO
# ============================================
def registrar_incidencia_retro(fecha: date, hora_incidencia: str, 
                               tipo_incidencia: str, descripcion: str, foto: str) -> Dict:
    """Registrar incidencia de retroexcavadora"""
    supabase = get_supabase_client()
    data = {
        "fecha": fecha.isoformat(),
        "hora_incidencia": hora_incidencia,
        "tipo_incidencia": tipo_incidencia,
        "descripcion": descripcion,
        "foto": foto
    }
    response = supabase.table("log_incidencia_retro").insert(data).execute()
    return response.data[0] if response.data else None

def obtener_incidencias_retro_por_fecha(fecha: date) -> List[Dict]:
    """Obtener incidencias por fecha"""
    supabase = get_supabase_client()
    response = supabase.table("log_incidencia_retro").select("*").eq("fecha", fecha.isoformat()).order("hora_incidencia").execute()
    return response.data if response.data else []

def eliminar_incidencia_retro(incidencia_id: str) -> bool:
    """Eliminar incidencia"""
    supabase = get_supabase_client()
    response = supabase.table("log_incidencia_retro").delete().eq("id", incidencia_id).execute()
    return response.data is not None

# ============================================
# CONTROL EXCAVACION
# ============================================
def registrar_control_excavacion(fecha: date, hora: str, profundidad: float, 
                                 metros_excavados: float, descripcion: str, foto: str) -> Dict:
    """Registrar control de excavación"""
    supabase = get_supabase_client()
    data = {
        "fecha": fecha.isoformat(),
        "hora": hora,
        "profundidad": profundidad,
        "metros_excavados": metros_excavados,
        "descripcion": descripcion,
        "foto": foto
    }
    response = supabase.table("control_excavacion").insert(data).execute()
    return response.data[0] if response.data else None

def obtener_excavacion_por_fecha(fecha: date) -> List[Dict]:
    """Obtener control de excavación por fecha"""
    supabase = get_supabase_client()
    response = supabase.table("control_excavacion").select("*").eq("fecha", fecha.isoformat()).order("hora").execute()
    return response.data if response.data else []

def obtener_excavacion_rango(fecha_inicio: date, fecha_fin: date) -> List[Dict]:
    """Obtener excavación en rango de fechas"""
    supabase = get_supabase_client()
    response = supabase.table("control_excavacion").select("*").gte("fecha", fecha_inicio.isoformat()).lte("fecha", fecha_fin.isoformat()).execute()
    return response.data if response.data else []

def eliminar_excavacion(excavacion_id: str) -> bool:
    """Eliminar control de excavación"""
    supabase = get_supabase_client()
    response = supabase.table("control_excavacion").delete().eq("id", excavacion_id).execute()
    return response.data is not None

# ============================================
# CONTROL PEGADO TUBERIA
# ============================================
def registrar_control_pegado(fecha: date, hora: str, tubos_pegados: int, 
                             descripcion: str, foto: str) -> Dict:
    """Registrar control de pegado de tubería"""
    supabase = get_supabase_client()
    data = {
        "fecha": fecha.isoformat(),
        "hora": hora,
        "tubos_pegados": tubos_pegados,
        "descripcion": descripcion,
        "foto": foto
    }
    response = supabase.table("control_pegado_tuberia").insert(data).execute()
    return response.data[0] if response.data else None

def obtener_pegado_por_fecha(fecha: date) -> List[Dict]:
    """Obtener control de pegado por fecha"""
    supabase = get_supabase_client()
    response = supabase.table("control_pegado_tuberia").select("*").eq("fecha", fecha.isoformat()).order("hora").execute()
    return response.data if response.data else []

def obtener_pegado_rango(fecha_inicio: date, fecha_fin: date) -> List[Dict]:
    """Obtener pegado en rango de fechas"""
    supabase = get_supabase_client()
    response = supabase.table("control_pegado_tuberia").select("*").gte("fecha", fecha_inicio.isoformat()).lte("fecha", fecha_fin.isoformat()).execute()
    return response.data if response.data else []

def eliminar_pegado(pegado_id: str) -> bool:
    """Eliminar control de pegado"""
    supabase = get_supabase_client()
    response = supabase.table("control_pegado_tuberia").delete().eq("id", pegado_id).execute()
    return response.data is not None