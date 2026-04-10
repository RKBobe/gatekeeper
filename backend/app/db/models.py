from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field

class ChatMessage(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    phone_number: str = Field(index=True)  # The sender's number
    role: str                              # "human" or "ai"
    content: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)