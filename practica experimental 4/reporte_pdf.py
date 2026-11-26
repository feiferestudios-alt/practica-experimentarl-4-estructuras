from fpdf import FPDF


def exportar_tabla_pdf(titulo, encabezados, filas, ruta_salida):
    # Entrada: titulo, encabezados, filas, ruta_salida
    # Proceso: generar documento PDF con tabla usando fpdf2
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 10, f"EcoMetal - {titulo}", ln=True, align="C")
    pdf.ln(5)

    pdf.set_font("Helvetica", "B", 10)
    ancho_col = (pdf.w - 20) / max(len(encabezados), 1)
    for col in encabezados:
        pdf.cell(ancho_col, 8, str(col), border=1, align="C")
    pdf.ln()

    pdf.set_font("Helvetica", "", 9)
    if not filas:
        pdf.cell(0, 8, "Sin registros.", border=1, align="C", ln=True)
    else:
        for fila in filas:
            for valor in fila:
                texto = str(valor)
                pdf.cell(ancho_col, 8, texto[:28], border=1, align="C")
            pdf.ln()

    # Salida: archivo PDF guardado en ruta_salida
    pdf.output(ruta_salida)