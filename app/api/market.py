from fastapi import APIRouter
from app.database.db import SessionLocal
from app.database.models import *
import pandas as pd
import json
from datetime import datetime, timedelta

router = APIRouter()

@router.get("/market")
def get_market():

    db = SessionLocal()

    try:
        latest_data = (
                        db.query(MarketData)
                        .order_by(MarketData.created_at.desc())
                        .limit(10)
                        .all()
                    )
        print("latest_data =",latest_data)
        print("latest_data =",type(latest_data))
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
        print(df)
        print(df.columns)
        df["s_no"] = df.index + 1
        df = df.sort_values(
            by="market_cap_rank",
            ascending=True
        )
        df["last_updated"] = pd.to_datetime(df["last_updated"], utc=True).dt.tz_convert("Asia/Kolkata").dt.strftime("%I:%M %p")
        

        datas = {
            "market_cap": sum(df["market_cap"]),
            "total_volume": sum(df["total_volume"]),
            "top_gain":max(df["price_change_percentage_24h"]),
            "top_gain_image":df.loc[
                df["price_change_percentage_24h"].idxmax(),
                "image"
            ],
            "low_gain":min(df["price_change_percentage_24h"]),
            "low_gain_image":df.loc[
                df["price_change_percentage_24h"].idxmin(),
                "image"
            ],
            "table_column":["S.No","Coin", "Price", "24h %", "Market Cap", "24h Volume", "Last Updated"],
            "coins_details":df[["s_no","image", "name","symbol", "price", "price_change_percentage_24h", "market_cap", "total_volume", "last_updated"]].to_dict(orient="records"),
            "pie_chart":dict(zip(df["name"],(
                df["market_cap"]
                /
                df["market_cap"].sum()
                * 100
            ).round(2))),
            "24h_value":dict(zip(df["name"],df["price_change_percentage_24h"])),
            "top_3_gainers":df[["name","high_24h"]].nlargest(3,"high_24h"),
            "top_3_losers":df[["name","low_24h"]].nlargest(3,"low_24h")

        }
        print("datas=",datas)

    except Exception as e:
        db.rollback()
        print("Error:", str(e))
    
    finally:
        db.close()

    return datas


@router.get("/coin/details/")
def get_coins_details():

    db = SessionLocal()

    try:
        latest_data = (
                        db.query(MarketData)
                        .order_by(MarketData.created_at.desc())
                        .limit(10)
                        .all()
                    )
        # data = [{column.name: getattr(row, column.name)
        #             for column in row.__table__.columns
        #     } for row in latest_data]

    except Exception as e:
        db.rollback()
        print("Error:", str(e))
    
    finally:
        db.close()

    return latest_data



@router.get("/piecheart/")
def piecheart_details():

    db = SessionLocal()

    try:
        latest_data = (
            db.query(
                Coin.name,
                MarketData.market_cap
            )
            .join(Coin, MarketData.coin_id == Coin.id)
            .order_by(MarketData.created_at.desc())
            .limit(10)
            .all()
        )

        df = pd.DataFrame([
                    {
                        "name": row.name,
                        "market_cap": row.market_cap
                    }
                    for row in latest_data
                ]
        )
        df["market_cap"]  =(df["market_cap"] / df["market_cap"].sum() * 100).round(2)
        result = df.to_dict(orient="records")
        return result

    except Exception as e:
        db.rollback()
        return {"error": str(e)}

    finally:
        db.close()


@router.get("/coindetails/")
def coin_details():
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
                "image": row.coin.image
            }
            for row in latest_data
        ])

        df = df[[
                "id","image","name","symbol","price","market_cap","total_volume",
                "high_24h","low_24h","price_change_24h","price_change_percentage_24h",
                "market_cap_rank","circulating_supply","total_supply","max_supply",
                "fully_diluted_valuation","ath","ath_change_percentage","atl",
                "atl_change_percentage","last_updated"
            ]]
        
        df["last_updated"] = pd.to_datetime(df["last_updated"], utc=True).dt.tz_convert("Asia/Kolkata").dt.strftime("%I:%M %p")

        df = df.fillna("")

        datas = {
            "coinDetails": df.sort_values(
                                by="market_cap_rank",
                                ascending=True
                            ).to_dict(orient="records"),
            # "table_column":["" if col == "image" else col for col in df.columns if col != "id"]
            "table_column":[
                            "","Name","Symbol","Price","Market Cap","Total Volume",
                "High_24h","Low_24h","Price Change 24h","Price Change Percentage 24h",
                "Market Cap Rank","Circulating Supply","Total Supply","Max Supply",
                "Diluted Valuation","Ath","Ath Change Percentage","Atl",
                "Atl Change Percentage","Last Updated"
                ]
        }
                

    except Exception as e:
        db.rollback()
        print("Error:", str(e))
    
    finally:
        db.close()

    return datas


@router.get("/getdata/")
def get_coin_details():
    db = SessionLocal()

    try:
        
        last_24_hours = datetime.utcnow() - timedelta(hours=24)

        latest_data = (
                        db.query(MarketData)
                        .filter(
                            MarketData.last_updated >= last_24_hours
                        )
                        .order_by(MarketData.created_at.desc())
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
                "image": row.coin.image
            }
            for row in latest_data
        ])
        
        coins = [row[0] for row in db.query(Coin.name).all()]
        
        return_datas = {
            "coins_name": coins,            
        }
        
        df = df.fillna("")
        df["time"] = pd.to_datetime(df["last_updated"], utc=True).dt.tz_convert("Asia/Kolkata").dt.strftime("%I:%M %p")
        
        result = {}

        for coin in coins:
            coin_df = df[df["name"] == coin]

            if coin_df.empty:
                continue

            common_df = coin_df.iloc[0]

            result[coin]={
                "name": coin,
                "image": common_df["image"],
                "symbol": common_df["symbol"],
                "price": float(common_df["price"]),
                "h24_change": float(common_df["price_change_percentage_24h"]),
                "market_cap": float(common_df["market_cap"]),
                "total_volume": float(common_df["total_volume"]),
                "circulating_supply": float(common_df["circulating_supply"]),
                "market_cap_rank": int(common_df["market_cap_rank"]),
                "graph": coin_df[["time", "price"]].to_dict("records"),
                "table_datas": coin_df[
                    [
                        "time", "price", "market_cap", "total_volume",
                        "high_24h", "low_24h", "price_change_24h",
                        "price_change_percentage_24h",
                        "circulating_supply", "total_supply", "max_supply",
                        "fully_diluted_valuation", "ath",
                        "ath_change_percentage", "atl",
                        "atl_change_percentage"
                    ]
                ].to_dict("records"),
                "columns": [
                    "Time", "Price (USD)", "Market Cap", "24h Volume",
                    "24h High", "24h Low", "24h Price Change",
                    "24h Change %",  "Circulating Supply",
                    "Total Supply", "Max Supply",
                    "Fully Diluted Valuation",
                    "All-Time High (ATH)",
                    "ATH Change %",
                    "All-Time Low (ATL)",
                    "ATL Change %"
                ]
            }
        
        return_datas["table_data"] = result
    except Exception as e:
        db.rollback()
        print("Error:", str(e))

    finally:
        db.close()
        
    return return_datas