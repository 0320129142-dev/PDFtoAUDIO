import PyPDF2
import pyttsx3


def pdf_to_mp3(pdf_file, mp3_file):
    # Inicializar motor de texto a voz
    engine = pyttsx3.init()
    engine.setProperty("rate", 150)  # Velocidad de voz
    engine.setProperty("volume", 0.9)  # Volumen (0.0 a 1.0)

    # Abrir PDF
    with open(pdf_file, "rb") as file:
        reader = PyPDF2.PdfReader(file)

        text = ""
        for page_num in range(len(reader.pages)):
            page = reader.pages[page_num]
            text += page.extract_text() + "\n"

    # Guardar como MP3
    engine.save_to_file(text, mp3_file)
    engine.runAndWait()
    print(f"✅ Conversión completada: {mp3_file}")

# Ejemplo de uso
pdf_to_mp3("La Segunda Guerra Mundial.pdf", "La_Segunda_Guerra_Mundial.mp3")