import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from google import genai
from google.genai import types

# 1. Initialisation du serveur FastAPI

app = FastAPI(title="Al Kalaam Chatbot API")
# Autoriser votre site web à interagir avec le backend Python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. Clé d'API Gemini (Remplacez par votre vraie clé depuis Google AI Studio)
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "VOTRE_CLE_API_GEMINI_ICI")
client = genai.Client(api_key=GEMINI_API_KEY)

# 3. Personnalité et Connaissances du Chatbot
SYSTEM_INSTRUCTION = """
Tu es l'assistant virtuel officiel d'Al Kalaam Communication, l'agence experte en art oratoire et communication digitale.
Ton rôle est d'accueillir chaleureusement les visiteurs, de répondre à leurs questions de façon claire et très professionnelle, et de les encourager à demander un devis ou à contacter l'équipe sur WhatsApp.

Informations officielles sur Al Kalaam Communication :
- Slogan : « Là où la perfection prend parole »
- Téléphone / WhatsApp : +221 78 190 53 11
- Email : alkalaamcommunication@gmail.com
- Adresse / Localisation : Keur Massar, Sénégal (déplacements possibles sur tout le territoire national).

Nos Prestations :
1. Modération & Animation : Cérémonies, panels, débats, galas, événements d'entreprise.
2. Voix Off : Spots publicitaires, documentaires, voix institutionnelles, mariages, cérémonies solennelles.
3. Éloquence & Art Oratoire : Coaching individuel, formations de groupe, leadership, développement personnel, préparation aux concours. (Possibilité d'accueillir le client ou de se déplacer sur l'ensemble du territoire national).
4. Communication & Médias : Gestion d'image de marque, création de visuels, stratégie réseaux sociaux, couverture média.

Tarification : Toutes les prestations sont sur devis personnalisé.
"""

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat_with_bot(request: ChatRequest):
    try:
        response = client.models.generate_content(
            model='gemini-1.5-flash',
            contents=request.message,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
                temperature=0.7,
            )
        )
        return {"response": response.text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
