import os
# Parche de seguridad para certificados en Python 3.14
os.environ["SSL_CERT_FILE"] = ""

import cv2
import numpy as np
import gradio as gr

# Descargar el detector de rostros y ojos oficial de OpenCV nativo
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')

def calcular_simetria_facial(frame):
    if frame is None:
        return None, "No se detectó cámara"
        
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)
    veredicto = "Escaneando rostro..."
    
    for (x, y, w, h) in faces:
        # Dibujar un recuadro verde en el rostro detectado
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        
        # Buscar ojos únicamente dentro de la región del rostro
        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]
        eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 4)
        
        # Dibujar círculos en los ojos encontrados
        for (ex, ey, ew, eh) in eyes:
            cv2.circle(roi_color, (int(ex + ew/2), int(ey + eh/2)), 5, (255, 0, 0), -1)
            
        # Si detecta exactamente ambos ojos, calculamos la alineación horizontal
        if len(eyes) >= 2:
            # Ordenar ojos de izquierda a derecha según su posición 'x'
            eyes = sorted(eyes, key=lambda e: e[0])
            y_ojo1 = eyes[0][1] + eyes[0][3]/2
            y_ojo2 = eyes[1][1] + eyes[1][3]/2
            
            # Diferencia de altura entre ambos ojos
            dist_vertical = abs(y_ojo1 - y_ojo2)
            
            if dist_vertical < 4:
                veredicto = "¡Nivel de simetría Premium! Todo un galán."
            elif dist_vertical < 12:
                veredicto = "Simetría promedio. Pasas la prueba con estilo."
            else:
                veredicto = "Simetría en mantenimiento. Hoy el ángulo no te favorece."
        else:
            veredicto = "Mira fijo a la cámara para alinear tus ojos..."
            
    return frame, veredicto

def filtro_simetria(frame):
    if frame is None: 
        return None, ""
    return calcular_simetria_facial(frame)

# Configuración ultra limpia y actualizada de Gradio
demo = gr.Interface(
    fn=filtro_simetria,
    inputs=gr.Image(sources="webcam", label="Cámara Selfie"),
    outputs=[
        gr.Image(label="Detector de Rostro"), 
        gr.Textbox(label="Veredicto del Detector")
    ],
    title="Detector de Feos - Filtro de Simetría (Edición Estable)"
)

if __name__ == "__main__":
    # Forzamos el procesamiento en tiempo real de forma externa
    demo.launch(share=False, inline=False)