from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.database import get_db
from app.features.conversation.models import ConversationLog
from app.features.conversation.schemas import CommandRequest
from app.core.engine import friday_voice
import datetime
import random

router = APIRouter(prefix="/api/v1/conversation", tags=["Dialogue Control"])

# Array of joke matrices for utility responses
JOKES = [
    "Why do programmers wear glasses? Because they can't C sharp.",
    "There are 10 types of people in the world: those who understand binary, and those who don't.",
    "How many programmers does it take to change a light bulb? None, that's a hardware problem.",
    "A SQL query walks into a bar, walks up to two tables and asks, 'Can I join you?'"
]

@router.get("/history")
async def get_chat_history(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(ConversationLog).order_by(ConversationLog.timestamp.desc()).limit(30))
    logs = result.scalars().all()
    return [{"sender": l.sender, "text": l.message, "time": l.timestamp.strftime('%H:%M:%S')} for l in reversed(logs)]

@router.post("/command")
async def process_user_instruction(payload: CommandRequest, db: AsyncSession = Depends(get_db)):
    user_msg = payload.text.strip().lower()
    
    # Save incoming user phrase
    user_log = ConversationLog(sender="user", message=payload.text.strip())
    db.add(user_log)
    
    # Defaults
    response_text = "Instruction received. Standing by."
    matched_intent = "generic_ack"
    
    # --- Intent Router Array Matrices ---
    if "time" in user_msg:
        response_text = f"The time is exactly {datetime.datetime.now().strftime('%H:%M')}."
        matched_intent = "get_time"
        
    elif "status" in user_msg or "diagnostic" in user_msg:
        response_text = "Core frameworks operating within expected thresholds."
        matched_intent = "system_diagnostic"
        
    elif "day" in user_msg or "date" in user_msg:
        response_text = f"Today is {datetime.datetime.now().strftime('%A, %B %d, %Y')}."
        matched_intent = "get_date"
        
    elif "joke" in user_msg:
        response_text = random.choice(JOKES)
        matched_intent = "tell_joke"
        
    elif "weather" in user_msg:
        # A sleek offline smart response until you link an OpenWeather token API key later
        response_text = "Atmospheric diagnostics indicate local conditions are stable. Scans show skies are currently clear with nominal barometric pressure."
        matched_intent = "get_weather"
        
    # Save and speak response text matching female persona parameters
    friday_log = ConversationLog(sender="friday", message=response_text, intent_matched=matched_intent, confidence_score=1.0)
    db.add(friday_log)
    await db.commit()
    
    friday_voice.speak(response_text)
    return {"status": "complete", "reply": response_text}
