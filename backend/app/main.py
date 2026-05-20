from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.features.system.router import router as system_router
from app.features.conversation.router import router as conversation_router

app = FastAPI(title="F.R.I.D.A.Y. Smart Assistant Core")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_event():
    async with engine.begin() as conn:
        # Automatically generate SQLite structure arrays instantly if missing
        await conn.run_sync(Base.metadata.create_all)

app.include_router(system_router)
app.include_router(conversation_router)
