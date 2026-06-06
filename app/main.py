from fastapi import FastAPI

from app.api.market import router as market_router
from app.api.analytics import router as analytics_router
from app.api.strategy import router as strategy_router
from app.database.models import Base
from app.database.db import engine

from app.scheduler.jobs import scheduler
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

origins = [
    "*"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)


Base.metadata.create_all(bind=engine)

scheduler.start()


app.include_router(market_router)
app.include_router(analytics_router)
app.include_router(strategy_router)