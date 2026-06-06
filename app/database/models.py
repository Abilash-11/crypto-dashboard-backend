from sqlalchemy import (Column, Integer, String, Float, DateTime, ForeignKey)
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime

Base = declarative_base()


class Coin(Base):
    __tablename__ = "coins"

    id = Column(Integer, primary_key=True, index=True)

    crypto_id = Column(String, nullable=False, unique=True)
    name = Column(String, nullable=False)
    symbol = Column(String, nullable=False, unique=True)
    image = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

    market_data = relationship(
        "MarketData",
        back_populates="coin",
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Coin {self.name} ({self.symbol})>"


class MarketData(Base):
    __tablename__ = "market_data"

    id = Column(Integer, primary_key=True, index=True)

    coin_id = Column( Integer, ForeignKey("coins.id"), nullable=False)
    price = Column(Float)
    market_cap = Column(Float)
    total_volume = Column(Float)
    high_24h = Column(Float)
    low_24h = Column(Float)
    price_change_24h = Column(Float)
    price_change_percentage_24h = Column(Float)
    market_cap_rank = Column(Integer)
    circulating_supply = Column(Float)
    total_supply = Column(Float)
    max_supply = Column(Float)
    fully_diluted_valuation = Column(Float)
    ath = Column(Float)
    ath_change_percentage = Column(Float)
    atl = Column(Float)
    atl_change_percentage = Column(Float)
    last_updated = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    coin = relationship("Coin", back_populates="market_data")

    def __repr__(self):
        return f"<MarketData CoinID={self.coin_id} Price={self.price}>"