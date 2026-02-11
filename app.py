# app.py - Lumus Lector
# Resum de textos i PDFs amb Gemini (Google AI)

import os
import sys
from pathlib import Path
from dotenv import load_dotenv
import google.generativeai as genai

# Carrega la clau API des de .env
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    print("Error: No s'ha trobat GEMINI_API_KEY al fitxer .env")
    print("1. Ves a https://aistudio.google.com/app/apikey")
    print("2. Crea una clau i posa-la en un fitxer .env així:")
    print("   GEMINI_API_KEY=la_teva_clau_aquí")
    sys.exit(1)

# Configura Gemini
genai.configure(api_key=GEMINI_API_KEY)

# Model recomanat per 2026: ràpid i potent per text/PDF
# Opcions: "gemini-3-flash" (ràpid/barat), "gemini-3-pro" (més intel·ligent)
model = genai.GenerativeModel("gemini-3-flash")  # canvia a "gemini-3-pro" si vols més qualitat

print("=== Lumus Lector - Resumidor amb Gemini ===\n")
print("Model utilitzat:", model.model_name)
print("Escriu 'sortir' per acabar.\n")

while True:
    opcio = input("Vols resumir [t]ext o [p]DF? (t/p/sortir): ").strip().lower()
    
    if opcio in ['sortir', 's', 'q', 'exit']:
        print("Fins aviat!")
        break
    
    if opcio == 't':
        text = input("\nEnganxa el text aquí (pots ser llarg):\n")
        if len(text.strip()) < 20:
            print("Text massa curt. Prova amb més contingut.")
            continue
        prompt = f"Resum molt clar i concís **en català** d'aquest text, en 5-8 línies màxim:\n\n{text}"
    
    elif opcio == 'p':
        pdf_path = input("\nRuta completa al PDF (ex: C:/Users/Tu/Documentos/informe.pdf): ").strip()
        pdf_path = Path(pdf_path)
        
        if not pdf_path.exists() or not pdf_path.is_file() or pdf_path.suffix.lower() != '.pdf':
            print("Error: No és un PDF vàlid o no existeix.")
            continue
        
        try:
            pdf_data = pdf_path.read_bytes()
            prompt = (
                "Llegeix aquest PDF i fes un resum clar i concís **en català** "
                "del contingut principal, destacant els punts clau, en 6-10 línies màxim."
            )
            # Enviem el PDF directament com a bytes (suportat per Gemini)
            response = model.generate_content([
                {"mime_type": "application/pdf", "data": pdf_data},
                prompt
            ])
            print("\nResum del PDF:\n")
            print(response.text)
            print("-" * 70)
            continue
        except Exception as e:
            print("Error al processar el PDF:", e)
            print("(Pot ser mida >50MB o problema de format. Prova un PDF més petit.)")
            continue
    
    else:
        print("Opció no vàlida. Usa 't' per text, 'p' per PDF.")
        continue

    # Per text normal
    try:
        response = model.generate_content(prompt)
        print("\nResum:\n")
        print(response.text)
        print("-" * 70)
    except Exception as e:
        print("Error amb Gemini:", e)
