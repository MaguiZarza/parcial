from reportlab.pdfgen import canvas
from io import BytesIO
from django.core.mail import EmailMessage

def generar_pdf(alumno):
    buffer = BytesIO()
    c = canvas.Canvas(buffer)
    c.drawString(100, 750, f"Alumno: {alumno.nombre} {alumno.apellido}")
    c.drawString(100, 730, f"Fecha de nacimiento: {alumno.fecha_nacimiento}")
    c.showPage()
    c.save()
    buffer.seek(0)
    return buffer

def enviar_pdf_por_correo(alumno, email_destino):
    pdf = generar_pdf(alumno)
    correo = EmailMessage(
        f"Datos del alumno {alumno.nombre}",
        "Adjunto PDF con los datos del alumno.",
        'tuemail@gmail.com',
        [email_destino],
    )
    correo.attach(f"{alumno.nombre}.pdf", pdf.read(), 'application/pdf')
    correo.send()
