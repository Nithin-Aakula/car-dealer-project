from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from supabase import create_client

import psycopg2
from psycopg2.extras import RealDictCursor
from backend.companies import router as company_router
from backend.cars import router as car_router
from backend.dealers import router as dealer_router
from backend.orders import router as order_router


import psycopg2


DB_URL = 'postgresql://postgres.kxgjorehvemigoifigyz:123456789@aws-1-ap-northeast-1.pooler.supabase.com:5432/postgres'


def get_conn():
    conn = psycopg2.connect(DB_URL)
    return conn
app=FastAPI()
app.include_router(company_router)
app.include_router(car_router)
app.include_router(dealer_router)
app.include_router(order_router)

@app.get('/')
def read_root():
    return {'Message':'Hello from Root'}