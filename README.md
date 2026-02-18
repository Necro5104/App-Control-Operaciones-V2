# Control de Operaciones 🏗️

Sistema de gestión y control de operaciones para proyectos de construcción, desarrollado con Streamlit y Supabase.

## 📋 Características

- **👥 Registro de Personal**: Gestión completa de trabajadores y operarios de maquinaria
- **📅 Control de Asistencia**: Registro diario de asistencia con incidencias
- **🚜 Control de Retroexcavadoras**: Monitoreo de maquinaria y registro de incidencias
- **✅ Control de Calidad**: 
  - Control de excavación (profundidad y metros excavados)
  - Control de pegado de tubería
- **📊 Dashboard**: Reportes, estadísticas y gráficos de tendencias
- **📄 Generación de PDF**: Reportes diarios en formato PDF

## 🚀 Tecnologías

- **Frontend**: Streamlit 1.40+
- **Backend**: Supabase (PostgreSQL)
- **Librerías**: 
  - pandas (análisis de datos)
  - plotly (gráficos interactivos)
  - fpdf2 (generación de PDFs)
  - Pillow (procesamiento de imágenes)

## 📦 Instalación

### 1. Clonar el repositorio

```bash
git clone <tu-repositorio>
cd control_operaciones
```

### 2. Crear entorno virtual (recomendado)

```bash
python -m venv venv
```

### 3. Activar el entorno virtual

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
.\venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

## ⚙️ Configuración

### 1. Configurar Supabase

1. Crea un proyecto en [Supabase](https://supabase.com)
2. Ejecuta el script `database_schema.sql` en el SQL Editor de Supabase
3. Crea un bucket de Storage llamado `fotos-operaciones` (público)

### 2. Configurar credenciales

Crea el archivo `.streamlit/secrets.toml` con tus credenciales:

```toml
[supabase]
url = "https://tu-proyecto.supabase.co"
key = "tu-anon-key-aqui"
```

**⚠️ IMPORTANTE**: Este archivo NO debe subirse a GitHub (ya está en `.gitignore`)

## 🎯 Uso

### Ejecutar la aplicación

```bash
streamlit run main.py
```

La aplicación se abrirá en `http://localhost:8501`

## 📁 Estructura del Proyecto

```
control_operaciones/
├── .streamlit/
│   └── secrets.toml          # Credenciales (NO subir a Git)
├── pages/
│   ├── 1_👥_Registro_Personal.py
│   ├── 2_📅_Control_Asistencia.py
│   ├── 3_🚜_Control_Retroexcavadoras.py
│   ├── 4_✅_Control_Calidad.py
│   └── 5_📊_Dashboard.py
├── utils/
│   ├── database.py           # Funciones de base de datos
│   ├── pdf_generator.py      # Generación de reportes PDF
│   └── auth.py               # Autenticación (futuro)
├── main.py                   # Página principal
├── database_schema.sql       # Esquema de base de datos
├── requirements.txt          # Dependencias
├── .gitignore
└── README.md
```

## 🗄️ Esquema de Base de Datos

El proyecto utiliza las siguientes tablas en PostgreSQL:

- `personal`: Información de trabajadores
- `asistencia`: Registro diario de asistencia
- `control_retroexcavadora`: Control de maquinaria
- `log_incidencia_retro`: Incidencias de retroexcavadoras
- `control_excavacion`: Mediciones de excavación
- `control_pegado_tuberia`: Control de pegado de tubos

## 📝 Notas de Desarrollo

### Requisitos del Sistema

- Python 3.8 o superior
- Conexión a internet (para Supabase)
- Navegador web moderno

### Variables de Entorno

Las credenciales se gestionan mediante `st.secrets` de Streamlit, que lee el archivo `.streamlit/secrets.toml`

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto es privado y de uso interno.

## 📧 Contacto

Para soporte: soporte@controloperaciones.com

---

**Versión**: 1.0.0  
**Última actualización**: Febrero 2026
