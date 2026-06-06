from fastapi import APIRouter
from app.database.db import SessionLocal
from app.database.models import *
import pandas as pd
import json
import numpy as np

router = APIRouter()

def get_score(row):
    score = 0

    # 24h Trend
    if row["price_change_percentage_24h"] > 5:
        score += 2
    elif row["price_change_percentage_24h"] > 0:
        score += 1
    else:
        score -= 1

    # Volume Strength
    if row["volume_strength"] > 10:
        score += 1
    elif row["volume_strength"] < 2:
        score -= 1

    # ATH Recovery
    if row["ath_recovery"] < 40:
        score += 1

    # Volatility
    if row["volatility_score"] > 15:
        score -= 1

    return score

def recommendation(score):
    if score >= 3:
        return "BUY"

    elif score >= 1:
        return "HOLD"

    else:
        return "SELL"

@router.get("/analytics")
def analytics():
    db = SessionLocal()

    try:
        latest_data = (
                        db.query(MarketData)
                        .order_by(MarketData.created_at.desc())
                        .limit(10)
                        .all()
                    )
        
        df = pd.DataFrame([
            {
                **{
                    column.name: getattr(row, column.name)
                    for column in row.__table__.columns
                },
                "name": row.coin.name,
                "symbol": row.coin.symbol,
                "image": row.coin.image,
            }
            for row in latest_data
        ])
        
        df["s_no"] = df.index + 1
        df = df.sort_values(
            by="market_cap_rank",
            ascending=True
        )

        df["last_updated"] = pd.to_datetime(df["last_updated"], utc=True).dt.tz_convert("Asia/Kolkata").dt.strftime("%I:%M %p")

        df["volume_strength"] = round((df["total_volume"]/df["market_cap"]) * 100, 2)

        df["ath_recovery"] = (df["price"] / df["ath"]) * 100

        df["volatility_score"] = round((
                            (df["high_24h"] - df["low_24h"]) / df["price"]
                        ) * 100,2)     
        df["risk_level"] = np.select(
            [
                df["volatility_score"] < 4,
                df["volatility_score"] < 10
            ],
            [
                "Low",
                "Medium"
            ],
            default="High"
        )         
        
        df["score"] = df.apply(get_score, axis=1)

        df["recommendation"] = df["score"].apply(
            recommendation
        )              

        datas = {

            "top_gainer":list(df.sort_values("price_change_percentage_24h",ascending=False)
                            .head(3)[["image", "name", "symbol", "price", "price_change_percentage_24h"]]
                            .to_dict("records")),
            "top_gainer_column":["Coin", "Price", "24h Change"],

            "top_losers":list(df.sort_values("price_change_percentage_24h", ascending=True)
                            .head(3)[["image", "name", "symbol", "price", "price_change_percentage_24h"]]
                            .to_dict("records")),
            "top_losers_column":["Coin", "Price", "24h Change"],

            "volume_analysis_24h":df[
                                ["name", "symbol", "total_volume", "volume_strength"]
                            ].to_dict("records"),
            "volume_analysis_column":["Coin", "Volume", "Volume/Market Cap"],

            "ath_recovery_anlst":df[
                ["image", "name", "symbol", "price", "ath", "ath_recovery"]].to_dict("records"),
            "ath_recovery_anlst_column":["Coin", "Price", "Ath", "From ATH"],

            "volatility_score":df[
                    ["name", "symbol", "high_24h", "low_24h", "volatility_score"]
                ].to_dict("records"),
            "volatility_score_column":["Coin", "High 24h", "Low 24h", "Volatility"],
            
            "risk_level":df[
                    ["name", "symbol", "volatility_score", "risk_level"]
                ].to_dict("records"),
            "risk_level_column":["Coin", "Volatility", "Risk Level"],
            
            "buy_sell_hold" : ( 
                    df[
                        [
                            "image", "name", "symbol", "price", "price_change_percentage_24h", "volume_strength",
                            "ath_recovery", "volatility_score", "score", "recommendation"
                        ]
                    ].sort_values("score", ascending=False).to_dict("records")
                ),
            "buy_sell_hold_column":["Coin", "Price", "24h Change", "Volume Strength",
                            "ATH Distance", "Volatility", "Score", "Recommendation"]


        }
        print("datas=",datas)

    except Exception as e:
        db.rollback()
        print("Error:", str(e))
    
    finally:
        db.close()

    return datas

