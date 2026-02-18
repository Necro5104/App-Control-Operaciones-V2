-- database_schema.sql
-- Ejecutar en el SQL Editor de Supabase

-- Habilitar extensiones
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- ============================================
-- TABLA: PERSONAL
-- ============================================
CREATE TABLE IF NOT EXISTS personal (
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL,
    dni VARCHAR(20) UNIQUE NOT NULL,
    telefono VARCHAR(20),
    tipo_trabajador VARCHAR(50) CHECK (tipo_trabajador IN ('trabajador', 'operario_maquina')),
    estado BOOLEAN DEFAULT true,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- ============================================
-- TABLA: ASISTENCIA
-- ============================================
CREATE TABLE IF NOT EXISTS asistencia (
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
    fecha DATE NOT NULL,
    personal_id UUID REFERENCES personal(id) ON DELETE CASCADE,
    hora_inicio TIME,
    incidencia VARCHAR(100),
    descripcion TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- ============================================
-- TABLA: CONTROL_RETROEXCAVADORA
-- ============================================
CREATE TABLE IF NOT EXISTS control_retroexcavadora (
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
    fecha DATE NOT NULL,
    operador_id UUID REFERENCES personal(id) ON DELETE CASCADE,
    hora_inicio TIME NOT NULL,
    hora_final TIME,
    foto_odometro_inicial TEXT,
    foto_odometro_final TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- ============================================
-- TABLA: LOG_INCIDENCIA_RETRO
-- ============================================
CREATE TABLE IF NOT EXISTS log_incidencia_retro (
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
    fecha DATE NOT NULL,
    hora_incidencia TIME NOT NULL,
    tipo_incidencia VARCHAR(100),
    descripcion TEXT,
    foto TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- ============================================
-- TABLA: CONTROL_EXCAVACION
-- ============================================
CREATE TABLE IF NOT EXISTS control_excavacion (
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
    fecha DATE NOT NULL,
    hora TIME NOT NULL,
    profundidad DECIMAL(10,2),
    metros_excavados DECIMAL(10,2),
    descripcion TEXT,
    foto TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- ============================================
-- TABLA: CONTROL_PEGADO_TUBERIA
-- ============================================
CREATE TABLE IF NOT EXISTS control_pegado_tuberia (
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
    fecha DATE NOT NULL,
    hora TIME NOT NULL,
    tubos_pegados INTEGER DEFAULT 0,
    descripcion TEXT,
    foto TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- ============================================
-- ÍNDICES PARA MEJORAR RENDIMIENTO
-- ============================================
CREATE INDEX IF NOT EXISTS idx_asistencia_fecha ON asistencia(fecha);
CREATE INDEX IF NOT EXISTS idx_asistencia_personal ON asistencia(personal_id);
CREATE INDEX IF NOT EXISTS idx_retro_fecha ON control_retroexcavadora(fecha);
CREATE INDEX IF NOT EXISTS idx_excavacion_fecha ON control_excavacion(fecha);
CREATE INDEX IF NOT EXISTS idx_pegado_fecha ON control_pegado_tuberia(fecha);

-- ============================================
-- TRIGGER PARA ACTUALIZAR updated_at
-- ============================================
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER update_personal_updated_at
    BEFORE UPDATE ON personal
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

-- ============================================
-- BUCKET PARA ALMACENAR FOTOS (Storage)
-- ============================================
-- Esto se configura en la interfaz de Supabase Storage
-- Crear bucket: 'fotos-operaciones' con acceso público