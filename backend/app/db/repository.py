from sqlmodel import Session, select
from app.db.models import ChatMessage
def get_chat_history(session: Session, phone_number: str, limit: int = 6):
    statement = select(ChatMessage).where(ChatMessage.phone_number == phone_number).order_by(ChatMessage.timestamp.desc()).limit(limit)
    results = session.exec(statement).all()

    # Reverse it so it's in chronological order for the AI
    return list(reversed(results))

def save_message(session: Session, phone_number: str, role: str, content: str):
    new_msg = ChatMessage(phone_number=phone_number, role=role, content=content)
    session.add(new_msg)
    session.commit()

