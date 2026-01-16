from fastapi import APIRouter
from fastapi.responses import JSONResponse
from backend.utils import get_conn

router = APIRouter(tags=['Dealers'])


#-----------------------------------------------------------------------------------------------------------------

#READ DEALERS
# All Dealers
@router.get('/get_dealers')
def get_dealers():
    conn = get_conn()
    cur = conn.cursor()
    script = 'SELECT * FROM dealers;'
    cur.execute(script)
    update = cur.fetchall()
    cur.close()
    conn.close()
    if not update:
        return {'Message':'Not able to find Dealers'}
    return update


#***********************************************
#READ DEALERS
# Dealers BY ID:

@router.get('/get_dealer/{dealer_id}')
def get_dealer_by_id(dealer_id):
    conn = get_conn()
    cur = conn.cursor()
    script = "SELECT * FROM dealers WHERE dealer_id=%s"
    value = (dealer_id,)
    cur.execute(script,value)
    update = cur.fetchone()
    cur.close()
    conn.close()
    if not update:
        return JSONResponse(content={'Message': f'[{dealer_id}] Dealer Not found'})
    return JSONResponse(content=update)
    

#-----------------------------------------------------------------------------------------------------------------
#CREATE A Dealer
@router.post('/create_dealer')
def create_dealer(dealer_id,dealer_name,showroom_name,dealer_number,dealer_location,capacity):
    conn = get_conn()
    cur = conn.cursor()
    script = "INSERT INTO dealers VALUES (%s,%s,%s,%s,%s,%s) RETURNING dealer_id,dealer_name,showroom_name,dealer_number,dealer_location,capacity"
    values =(dealer_id,dealer_name,showroom_name,dealer_number,dealer_location,capacity)
    cur.execute(script,values)
    conn.commit()
    update = cur.fetchall()
    cur.close()
    conn.close()
    if not update:
        return {'Message':f'[{dealer_name}] Dealer Wasn not created '}
    return{"Message":f"[{dealer_name}] <-- Created Successfully"}

#-----------------------------------------------------------------------------------------------------------------
#UPDATE DEALER DETAILS

@router.put("/update_dealer/{dealer_id}")
def update_dealer(new_dealer_id,dealer_id,dealer_name,showroom_name,dealer_number,dealer_location,capacity):
    conn = get_conn()
    cur = conn.cursor()
    query = "UPDATE dealers SET  dealer_id = %s ,dealer_name=%s,showroom_name=%s,dealer_number=%s,dealer_location=%s,capacity=%s WHERE dealer_id =%s RETURNING dealer_name,showroom_name,dealer_number,dealer_location,capacity,dealer_id"
    values = (new_dealer_id,dealer_name,showroom_name,dealer_number,dealer_location,capacity,dealer_id)
    cur.execute(query, values)
    conn.commit()
    update = cur.fetchall()
    cur.close()
    conn.close()
    if not update :
        return {'Message':f'[{dealer_id}] Not Found'}
    return {"message": f'[{dealer_name}] <-- Dealers Details updated'}


#-----------------------------------------------------------------------------------------------------------------
#Modify DEALER DETAILS

@router.patch("/modify_dealer/{dealer_id}")
def modify_dealer(dealer_name,showroom_name,dealer_number,dealer_location,capacity,dealer_id):
    conn = get_conn()
    cur = conn.cursor()
    query = "UPDATE dealers SET  dealer_name=%s,showroom_name=%s,dealer_number=%s,dealer_location=%s,capacity=%s WHERE dealer_id =%s RETURNING dealer_id,dealer_name,showroom_name,dealer_number,dealer_location,capacity"
    values = (dealer_name,showroom_name,dealer_number,dealer_location,capacity,dealer_id)
    cur.execute(query, values)
    conn.commit()
    update = cur.fetchall()
    cur.close()
    conn.close()
    if not update :
        return {'Message':f'Dealer # [{dealer_id}] Not Found'}
    return {"message": f'[{dealer_name}] <-- Dealers Details Modified'}

#-----------------------------------------------------------------------------------------------------------------
#DELETE DEALERS

@router.delete("/delete_dealer/{dealer_id}")
def delete_dealer(dealer_id):
    conn = get_conn()
    cur = conn.cursor()
    query = " DELETE FROM dealers WHERE dealer_id =%s RETURNING dealer_id,dealer_name,showroom_name,dealer_number,dealer_location,capacity"
    values = (dealer_id,)
    cur.execute(query,values)
    conn.commit()
    update = cur.fetchall()
    cur.close()
    conn.close()
    if not update :
        return {'Message':f'Dealer #[{dealer_id}] Not Found'}
    return{"Message" : f"Dealer [{dealer_id}] Deleted successfull"}

#-----------------------------------------------------------------------------------------------------------------
# COUNT DEALERS
def count_dealers():
    conn = get_conn()
    cur = conn.cursor()
    script= 'SELECT COUNT (dealer_id) FROM dealers '
    cur.execute(script)
    update =cur.fetchall()
    cur.close()
    conn.close()
    return update