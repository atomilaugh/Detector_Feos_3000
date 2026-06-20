🎭 Detector de Feos - Filtro de Simetría Facial (Edición Estable)

¡Bienvenido al Detector de Feos! Este es un proyecto de software interactivo desarrollado en Python que utiliza visión artificial para escanear el rostro del usuario a través de la webcam, detectar la ubicación de sus ojos y calcular un veredicto divertido basado en la simetría horizontal de su rostro.

Desarrollado como parte del proceso de aprendizaje en programación y lógica con Python, utilizando interfaces web locales y procesamiento de imágenes en tiempo real.

🚀 Características Clave

Detección en tiempo real: Captura de video directa desde la webcam mediante componentes web optimizados.

Procesamiento estable: Utiliza clasificadores avanzados nativos de OpenCV (Haar Cascades) para garantizar compatibilidad total con entornos modernos (Python 3.14+).

Interfaz Interactiva: Montado sobre una interfaz gráfica web limpia y minimalista provista por Gradio.

Arquitectura Limpia: Código modularizado, optimizado para evitar cuellos de botella y problemas de red locales.

🛠️ Tecnologías Utilizadas

Python: Lenguaje de programación principal (Versión de desarrollo: 3.14).

OpenCV (Open Source Computer Vision Library): Procesamiento digital de imágenes y de visión artificial.

Gradio: Framework rápido para la creación de interfaces web de scripts de Python.

📦 Requisitos e Instalación

Para replicar y ejecutar este proyecto de forma local en tu computadora, sigue estos pasos estructurados desde tu terminal:

1. Clonar el repositorio y acceder

git clone [https://github.com/atomilaugh/Detector_Feos_3000.git](https://github.com/atomilaugh/Detector_Feos_3000.git)
cd Detector_Feos


2. Configurar el Entorno Virtual

Crea un entorno virtual limpio aislado de las librerías globales del sistema para evitar conflictos:

python -m venv .venv --without-pip
.venv\Scripts\activate


3. Instalar dependencias esenciales

Inyecta el gestor de paquetes de forma manual e instala las dependencias utilizando los binarios optimizados para Windows:

# Descargar e instalar pip de forma segura
Invoke-WebRequest -Uri "[https://bootstrap.pypa.io/get-pip.py](https://bootstrap.pypa.io/get-pip.py)" -OutFile "get-pip.py"
python get-pip.py

# Instalar librerías requeridas
pip install numpy --prefer-binary
pip install opencv-python-headless --prefer-binary
pip install gradio --prefer-binary


🎮 Modo de Uso

Una vez que tengas el entorno activo y las librerías instaladas, arranca la aplicación con el siguiente comando:

python app.py
