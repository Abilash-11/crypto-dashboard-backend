from fastapi import APIRouter
from app.services.coingecko import get_market_data
from apscheduler.schedulers.background import BackgroundScheduler

from app.services.coingecko import get_market_data
from app.database.models import *
from app.database.db import SessionLocal
from datetime import datetime




router = APIRouter()

@router.get("/markets")
def markets():
    data = get_market_data()
    print(data)
    return data


scheduler = BackgroundScheduler()

def fetch_market_data():

    db = SessionLocal()
    try:

        data = get_market_data()

        for coin_data in data:

            coin = (db.query(Coin).filter(
                Coin.crypto_id == coin_data["id"]
            ).first())

            if not coin:
                coin =Coin(
                    crypto_id=coin_data["id"],
                    name=coin_data["name"],
                    symbol=coin_data["symbol"],
                    image=coin_data["image"],
                    created_at=datetime.strptime(
                        coin_data["atl_date"],
                        "%Y-%m-%dT%H:%M:%S.%fZ"
                    )
                    )
                db.add(coin)
                db.commit()
                db.refresh(coin)

            market_data = MarketData(
                    coin_id=coin.id,
                    price=coin_data["current_price"],
                    market_cap=coin_data["market_cap"],
                    total_volume=coin_data["total_volume"],
                    high_24h=coin_data["high_24h"],
                    low_24h=coin_data["low_24h"],
                    price_change_24h=coin_data["price_change_24h"],
                    price_change_percentage_24h=coin_data["price_change_percentage_24h"],
                    market_cap_rank=coin_data["market_cap_rank"],
                    circulating_supply=coin_data["circulating_supply"],
                    total_supply=coin_data["total_supply"],
                    max_supply=coin_data["max_supply"],
                    fully_diluted_valuation=coin_data["fully_diluted_valuation"],
                    ath=coin_data["ath"],
                    ath_change_percentage=coin_data["ath_change_percentage"],
                    atl=coin_data["atl"],
                    atl_change_percentage=coin_data["atl_change_percentage"],
                    last_updated=datetime.strptime(
                    coin_data["last_updated"],
                    "%Y-%m-%dT%H:%M:%S.%fZ"
                    )
            )

            db.add(market_data)
            db.commit()


    except Exception as e:
        db.rollback()
        print("Error:", str(e))

    finally:
        db.close()

scheduler.add_job(
    fetch_market_data,
    "interval",
    minutes=5
)