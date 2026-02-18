from fpdf import FPDF
from datetime import date
import pandas as pd
from typing import List, Dict
import base64
import io

class PDFReport(FPDF):
    """Clase para generar reportes PDF"""
    
    def header(self):
        self.set_font('Arial', 'B', 14)
        self.cell(0, 10, 'Control Operaciones - Reporte Diario', 0, 1, 'C')
        self.set_font('Arial', 'I', 10)
        self.cell(0, 5, f'Fecha: {self.fecha_reporte}', 0, 1, 'C')
        self.ln(5)
    
    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Página {self.page_no()}', 0, 0, 'C')
    
    def chapter_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.set_fill_color(200, 220, 255)
        self.cell(0, 8, title, 0, 1, 'L', 1)
        self.ln(3)
    
    def chapter_body(self, body):
        self.set_font('Arial', '', 10)
        self.multi_cell(0, 6, body)
        self.ln()

def generar_reporte_pdf(fecha: date, asistencia: List[Dict], 
                        excavacion: List[Dict], pegado: List[Dict]) -> bytes:
    """Generar reporte PDF con la información del día"""
    
    pdf = PDFReport()
    pdf.fecha_reporte = fecha.strftime('%d/%m/%Y')
    pdf.add_page()
    
    # ============================================
    # SECCIÓN: ASISTENCIA
    # ============================================
    pdf.chapter_title('📅 CONTROL DE ASISTENCIA')
    
    if asistencia:
        df_asistencia = pd.DataFrame(asistencia)
        
        # Crear tabla
        pdf.set_font('Arial', 'B', 9)
        headers = ['Nombre', 'DNI', 'Hora Inicio', 'Incidencia']
        col_widths = [50, 30, 25, 85]
        
        # Header
        for i, header in enumerate(headers):
            pdf.cell(col_widths[i], 7, header, 1, 0, 'C', 1)
        pdf.ln()
        
        # Datos
        pdf.set_font('Arial', '', 8)
        for row in asistencia:
            personal = row.get('personal', {})
            nombre = personal.get('nombre', 'N/A')[:25]
            dni = personal.get('dni', 'N/A')
            hora = row.get('hora_inicio', 'N/A')
            incidencia = row.get('incidencia', 'N/A')[:40]
            
            pdf.cell(col_widths[0], 6, nombre, 1)
            pdf.cell(col_widths[1], 6, dni, 1)
            pdf.cell(col_widths[2], 6, str(hora), 1)
            pdf.cell(col_widths[3], 6, incidencia, 1)
            pdf.ln()
    else:
        pdf.chapter_body('No hay registros de asistencia para esta fecha.')
    
    pdf.ln(5)
    
    # ============================================
    # SECCIÓN: METROS EXCAVADOS
    # ============================================
    pdf.chapter_title('⛏️ CONTROL DE EXCAVACIÓN')
    
    if excavacion:
        total_metros = sum(item.get('metros_excavados', 0) for item in excavacion)
        pdf.set_font('Arial', 'B', 10)
        pdf.cell(0, 8, f'Total Metros Excavados: {total_metros:.2f} m', 0, 1, 'L')
        pdf.ln(2)
        
        pdf.set_font('Arial', 'B', 9)
        headers = ['Hora', 'Profundidad (m)', 'Metros', 'Descripción']
        col_widths = [20, 30, 30, 110]
        
        for i, header in enumerate(headers):
            pdf.cell(col_widths[i], 7, header, 1, 0, 'C', 1)
        pdf.ln()
        
        pdf.set_font('Arial', '', 8)
        for row in excavacion:
            hora = str(row.get('hora', 'N/A'))
            profundidad = f"{row.get('profundidad', 0):.2f}"
            metros = f"{row.get('metros_excavados', 0):.2f}"
            descripcion = (row.get('descripcion', '') or '')[:50]
            
            pdf.cell(col_widths[0], 6, hora, 1)
            pdf.cell(col_widths[1], 6, profundidad, 1)
            pdf.cell(col_widths[2], 6, metros, 1)
            pdf.cell(col_widths[3], 6, descripcion, 1)
            pdf.ln()
    else:
        pdf.chapter_body('No hay registros de excavación para esta fecha.')
    
    pdf.ln(5)
    
    # ============================================
    # SECCIÓN: TUBOS PEGADOS
    # ============================================
    pdf.chapter_title('🔧 CONTROL DE PEGADO DE TUBERÍA')
    
    if pegado:
        total_tubos = sum(item.get('tubos_pegados', 0) for item in pegado)
        pdf.set_font('Arial', 'B', 10)
        pdf.cell(0, 8, f'Total Tubos Pegados: {total_tubos}', 0, 1, 'L')
        pdf.ln(2)
        
        pdf.set_font('Arial', 'B', 9)
        headers = ['Hora', 'Tubos', 'Descripción']
        col_widths = [30, 30, 130]
        
        for i, header in enumerate(headers):
            pdf.cell(col_widths[i], 7, header, 1, 0, 'C', 1)
        pdf.ln()
        
        pdf.set_font('Arial', '', 8)
        for row in pegado:
            hora = str(row.get('hora', 'N/A'))
            tubos = str(row.get('tubos_pegados', 0))
            descripcion = (row.get('descripcion', '') or '')[:60]
            
            pdf.cell(col_widths[0], 6, hora, 1)
            pdf.cell(col_widths[1], 6, tubos, 1)
            pdf.cell(col_widths[2], 6, descripcion, 1)
            pdf.ln()
    else:
        pdf.chapter_body('No hay registros de pegado de tubería para esta fecha.')
    
    pdf.ln(10)
    
    # ============================================
    # RESUMEN
    # ============================================
    pdf.chapter_title('📊 RESUMEN DEL DÍA')
    
    total_asistencia = len(asistencia)
    total_metros = sum(item.get('metros_excavados', 0) for item in excavacion) if excavacion else 0
    total_tubos = sum(item.get('tubos_pegados', 0) for item in pegado) if pegado else 0
    
    resumen = f"""
    • Personal Asistente: {total_asistencia} trabajadores
    • Total Metros Excavados: {total_metros:.2f} metros
    • Total Tubos Pegados: {total_tubos} tubos
    
    Reporte generado automáticamente por Sistema Control Operaciones
    """
    
    pdf.chapter_body(resumen)
    
    # Convertir a bytes
    pdf_bytes = pdf.output(dest='S').encode('latin-1')
    return pdf_bytes