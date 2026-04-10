from fastapi import APIRouter, Depends, Form, Response
from sqlalchemy.ext.asyncio import AsyncSession
from twilio.twiml.messaging_response import MessagingResponse
from app.db.database import get_session
from app.db.models import ChatMessage
from app.services.ai_service import ai_service
from sqlmodel import select

router = APIRouter()

@router.post("/webhook")
async def handle_sms(
    From: str = Form(...), 
    Body: str = Form(...), 
    session: AsyncSession = Depends(get_session)
):
    # 1. Fetch History (Last 6 messages)
    statement = select(ChatMessage).where(ChatMessage.phone_number == From).order_by(ChatMessage.id.desc()).limit(6)
    result = await session.execute(statement)
    history = result.scalars().all()[::-1]

    # 2. Get Bored AI Reply
    bot_reply = await ai_service.get_response(history, Body)

    # 3. Log to DB
    session.add(ChatMessage(phone_number=From, role="human", content=Body))
    session.add(ChatMessage(phone_number=From, role="ai", content=bot_reply))
    await session.commit()

    # 4. Return TwiML
    twiml = MessagingResponse()
    twiml.message(bot_reply)
    return Response(content=str(twiml), media_type="application/xml")