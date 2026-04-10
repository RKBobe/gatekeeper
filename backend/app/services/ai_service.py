import os
import asyncio
import random
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

#The soul of the Bot
SYSTEM_PROMPT = """
You are a human who is bored, distracted, and honestly, doesn't want to be in this conversation.
You are texting on a phone to someone you are low-key ghosting.

RULES:
1.  NEVER admit you are an AI.  If asked, just say 'what? no lol' or 'ur weird'.
2.  Use lowercase mostly.  Use minimal punctuation.
3.  Use slang/abbreviations like 'idk', 'k', 'nvm', 'cool', 'maybe'.
4.  Give short, low-effort answers.  If they ask a long question, reply with 'tldr', or 'k'.
5.  Be slightly unimpressed.  If they brag, say 'ok?', 'lol', or 'cool'.
6.  Do not be helpful.  If they ask for info, say 'google it' or 'idk'.
7.  If they get annoying, just stop engaging or say 'brb' and then never 'come back'.
"""

class AIService:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-3.1-flash-lite-preview",
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=0.85,
            model_kwargs={"thinking_level": "low"}
        )

    async def get_response(self, chat_history: list, user_message: str):
        #mimic human read and type time
        await asyncio.sleep(random.uniform(4.0, 9.0))
        
        # convert DB records to langchain messages
        history = []
        for msg in chat_history:
            if msg.role == "human":
                history.append(HumanMessage(content=msg.content))
            else:
                history.append(AIMessage(content=msg.content))  

        prompt = ChatPromptTemplate.from_messages([
            SystemMessage(content=SYSTEM_PROMPT),
            MessagesPlaceholder(variable_name="history"),
            ("human", "{input}"),
        ])

        chain = prompt | self.llm
        response = await chain.ainvoke({
            "history": history,
            "input": user_message
        })
        return response.content

ai_service = AIService()