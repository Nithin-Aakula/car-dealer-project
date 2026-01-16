from fastapi import APIRouter
from fastapi.responses import JSONResponse
from backend.utils import get_conn

router = APIRouter(tags=['Companies'])


#-----------------------------------------------------------------------------------------------------------------

#READ COMPANIES
@router.get('/get_companies')
def get_companies():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute('SELECT * FROM companies ORDER BY company_id ASC;')
    update = cur.fetchall()
    cur.close()
    conn.close()
    if not update:
        return {'Message':'Not able to find Companies'}
    return update

#***********************************************

@router.get('/get_company/{company_id}')
def get_company_by_id(company_id):
    conn = get_conn()
    cur = conn.cursor()
    script = "SELECT * FROM companies WHERE company_id=%s"
    value = (company_id,)
    cur.execute(script,value)
    update = cur.fetchone()
    if not update:
        return JSONResponse(content={'Message': 'Company Not found'})
    cur.close()
    conn.close()
    return JSONResponse(content=update)
    

#-----------------------------------------------------------------------------------------------------------------
#CREATE A COMPANY
@router.post('/create_company')
def create_company(company_id,company_name,company_location,company_number):
    conn = get_conn()
    cur = conn.cursor()
    script = "INSERT INTO companies VALUES (%s,%s,%s,%s) RETURNING company_id,company_name,company_location,company_number"
    values =(company_id,company_name,company_location,company_number)
    cur.execute(script,values)
    conn.commit()
    update = cur.fetchall()
    cur.close()
    conn.close()
    if not update:
        return {'Message':f'[{company_name}] Company Wasn not created '}
    return{"Message":f"[{company_name}] <-- Created Successfully"}

#-----------------------------------------------------------------------------------------------------------------
#UPDATE COMPANY DETAILS

@router.put("/update_company/{company_id}")
def update_company(company_id,new_company_id,company_name, company_location,company_number):
    conn = get_conn()
    cur = conn.cursor()
    query = "UPDATE companies SET  company_id = %s ,company_name=%s, company_location=%s,company_number=%s WHERE company_id =%s RETURNING company_id,company_name,company_location,company_number"
    values = (new_company_id,company_name, company_location,company_number,company_id,)
    cur.execute(query, values)
    conn.commit()
    update = cur.fetchall()
    cur.close()
    conn.close()
    if not update :
        return {'Message':f'[{company_name}] Not Found'}
    return {"message": f'[{company_name}] <-- Company Details updated'}

#-----------------------------------------------------------------------------------------------------------------
#Modify COMPANY DETAILS

@router.patch("/modify_company/{company_id}")
def modify_company(company_id, company_name, company_location,company_number):
    conn = get_conn()
    cur = conn.cursor()
    query = "UPDATE companies SET  company_name = %s , company_location=%s,company_number=%s WHERE company_id =%s RETURNING company_id,company_name,company_location,company_number"
    values = (company_name, company_location,company_number,company_id)
    cur.execute(query, values)
    conn.commit()
    update = cur.fetchall()
    cur.close()
    conn.close()
    if not update:
        return {'Message':f'Compnay ID #[{company_id}] Not Found'}
    
    return {'Message':f'[{company_name}] Modified Successfully'}

#-----------------------------------------------------------------------------------------------------------------
#DELETE COMPANY 

@router.delete("/delete_company/{company_id}")
def delete_company(company_id):
    conn = get_conn()
    cur = conn.cursor()
    query = " DELETE FROM companies WHERE company_id =%s RETURNING company_id,company_name,company_location,company_number"
    values = (company_id,)
    cur.execute(query,values)
    conn.commit()
    update = cur.fetchone()
    cur.close()
    conn.close()
    if not update :
        return {'Message':f'[{company_id}] Not Found'}
    return{"Message" : f"[{company_id}] Deleted successfull"}

#-----------------------------------------------------------------------------------------------------------------
# COUNT COMPANIES
def count_companies():
    conn = get_conn()
    cur = conn.cursor()
    script= 'SELECT COUNT(company_id) FROM companies '
    cur.execute(script)
    update =cur.fetchall()
    cur.close()
    conn.close()
    return update