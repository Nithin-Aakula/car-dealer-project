from fastapi import APIRouter
from fastapi.responses import JSONResponse
from backend.utils import get_conn
from datetime import date

router = APIRouter(tags=['Cars'])

#-----------------------------------------------------------------------------------------------------------------

#READ CARS
# All CARS
@router.get('/get_cars')
def get_cars():
    conn = get_conn()
    cur = conn.cursor()
    script = 'SELECT * FROM cars ;'
    cur.execute(script)
    update = cur.fetchall()
    cur.close()
    conn.close()
    if not update:
        return {'Message':'Not able to find Cars'}
    return update
    


#***********************************************
#READ CARS
# CARS BY ID:

@router.get('/get_car/{car_id}')
def get_car_by_id(car_id):
    conn = get_conn()
    cur = conn.cursor()
    script = "SELECT * FROM cars WHERE car_id=%s"
    value = (car_id,)
    cur.execute(script,value)
    update = cur.fetchone()
    cur.close()
    conn.close()
    if not update:
        return {'Message': f'[{car_id}] Car Not found'}
    return update
    

#-----------------------------------------------------------------------------------------------------------------
#CREATE CARS
@router.post('/create_car')
def create_car(car_id,car_model,fuel_type,company_id,released_date,purpose,price,stock):
    conn = get_conn()
    cur = conn.cursor()
    script = "INSERT INTO cars VALUES (%s,%s,%s,%s,%s,%s,%s,%s) RETURNING car_model,fuel_type,company_id,released_date,purpose,price,stock,car_id"
    values =(car_id,car_model,fuel_type,company_id,released_date,purpose,price,stock)
    cur.execute(script,values)
    conn.commit()
    update = cur.fetchall()
    cur.close()
    conn.close()
    if not update:
        return {'Message':f'[{car_model}] Car Wasn not created '}
    return{"Message":f"[{car_model}] <-- Created Successfully"}

#-----------------------------------------------------------------------------------------------------------------
#UPDATE CAR 

@router.put("/update_car/{car_id}")
def update_car(new_car_id,car_id,car_model,fuel_type,company_id,released_date,purpose,price,stock):
    conn = get_conn()
    cur = conn.cursor()
    query = "UPDATE cars SET car_id = %s,car_model=%s,fuel_type=%s,company_id=%s,released_date=%s,purpose=%s,price=%s,stock=%s WHERE car_id =%s RETURNING car_model,fuel_type,company_id,released_date,purpose,price,stock,car_id"
    values = (new_car_id,car_model,fuel_type,company_id,released_date,purpose,price,stock,car_id)
    cur.execute(query, values)
    conn.commit()
    update = cur.fetchall()
    cur.close()
    conn.close()
    if not update :
        return {'Message':f'[{car_id}] Not Found'}
    return {"message": f'[{car_model}] <-- Car Details updated'}


#-----------------------------------------------------------------------------------------------------------------
#Modify  CAR 

@router.patch("/modify_car/{car_id}")
def modify_car(car_id,car_model,fuel_type,company_id,released_date,purpose,price,stock):
    conn = get_conn()
    cur = conn.cursor()
    query = "UPDATE cars SET  car_model=%s,fuel_type=%s,company_id=%s,released_date=%s,purpose=%s,price=%s,stock=%s WHERE car_id =%s RETURNING car_model,fuel_type,company_id,released_date,purpose,price,stock,car_id"
    values = (car_model,fuel_type,company_id,released_date,purpose,price,stock,car_id)
    cur.execute(query, values)
    conn.commit()
    update = cur.fetchall()
    cur.close()
    conn.close()
    if not update :
        return {'Message':f'[{car_id}] Not Found'}
    return {"message": f'[{car_model}] <-- Car Details updated'}

#-----------------------------------------------------------------------------------------------------------------
#DELETE A CAR

@router.delete("/delete_car/{car_id}")
def delete_car(car_id):
    conn = get_conn()
    cur = conn.cursor()
    query = "  DELETE FROM cars WHERE car_id =%s RETURNING car_model,fuel_type,company_id,released_date,purpose,price,stock,car_id"
    values = (car_id,)
    cur.execute(query,values)
    conn.commit()
    update = cur.fetchall()
    cur.close()
    conn.close()
    if not update :
        return {'Message':f'Car #[{car_id}] Not Found'}
    return{"Message" : f"Car [{car_id}] Deleted successfull"}

#-----------------------------------------------------------------------------------------------------------------
# COUNT CARS
def count_cars():
    conn = get_conn()
    cur = conn.cursor()
    script= 'SELECT COUNT (car_id) FROM cars '
    cur.execute(script)
    update =cur.fetchall()
    cur.close()
    conn.close()
    return update
#
# read car :
def read_car():
    conn = get_conn()
    cur = conn.cursor()
    script = '''select   ca.car_id , ca.car_model, ca.fuel_type, co.company_name, ca.released_date, ca.purpose, ca.price  
                from cars ca 
                join companies co 
                on ca.company_id = co.company_id 
                ORDER BY car_id ASC;'''
    cur.execute(script)
    update = cur.fetchall()
    cur.close()
    conn.close()
    return update 


