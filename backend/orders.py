from fastapi import APIRouter
from fastapi.responses import JSONResponse
from backend.utils import get_conn

router = APIRouter(tags=['Orders'])


# -----------------------------------------------------------------------------------------------------------------
# READ ALL ORDERS (raw table)
@router.get('/get_orders')
def get_orders():
    conn = get_conn()
    cur = conn.cursor()
    script = 'SELECT * FROM orders;'
    cur.execute(script)
    rows = cur.fetchall()
    cur.close()
    conn.close()
    if not rows:
        return {'Message': 'Not able to find orders'}
    return rows


# -----------------------------------------------------------------------------------------------------------------
# READ SINGLE ORDER BY ID (from orders table)
@router.get('/get_order/{order_id}')
def get_order_by_id(order_id):
    conn = get_conn()
    cur = conn.cursor()
    script = "SELECT * FROM orders WHERE order_id = %s"
    value = (order_id,)
    cur.execute(script, value)
    row = cur.fetchone()
    cur.close()
    conn.close()
    if not row:
        return {'Message': f'[{order_id}] order not found'}
    return row


# -----------------------------------------------------------------------------------------------------------------
# CREATE AN ORDER
@router.post('/create_order')
def create_order(order_id, order_date, dealer_id, car_id, status, car_quantity, total_amount):
    """
    Expects query params:
    order_id, order_date, dealer_id, car_id, status, car_quantity, total_amount
    company_id is looked up from the cars table based on car_id.
    """
    conn = get_conn()
    cur = conn.cursor()

    # 1) Get company_id from the cars table using car_id
    cur.execute("SELECT company_id FROM cars WHERE car_id = %s", (car_id,))
    row = cur.fetchone()
    if not row:
        cur.close()
        conn.close()
        return {"Message": f"Car [{car_id}] not found, cannot create order."}

    company_id = row[0]

    # 2) Insert into orders with all columns (including company_id)
    script = """
        INSERT INTO orders
            (order_id, order_date, dealer_id, car_id, company_id, status, car_quantity, total_amount)
        VALUES
            (%s,       %s,         %s,        %s,      %s,          %s,           %s,           %s)
        RETURNING order_id, order_date, dealer_id, car_id, company_id, status, car_quantity, total_amount
    """
    values = (order_id, order_date, dealer_id, car_id, company_id, status, car_quantity, total_amount)

    cur.execute(script, values)
    conn.commit()
    rows = cur.fetchall()
    cur.close()
    conn.close()

    if not rows:
        return {'Message': f'[{order_id}] Order was not created'}
    return {"Message": f"[{order_id}] <-- Created Successfully"}


# -----------------------------------------------------------------------------------------------------------------
# UPDATE ORDER (full update with new_order_id)
@router.put("/update_order/{order_id}")
def update_order(new_order_id, order_id, order_date, dealer_id, car_id, status, car_quantity, total_amount):
    conn = get_conn()
    cur = conn.cursor()
    query = """
        UPDATE orders
        SET order_id = %s,
            order_date = %s,
            dealer_id = %s,
            car_id = %s,
            status = %s,
            car_quantity = %s,
            total_amount = %s
        WHERE order_id = %s
        RETURNING order_id, order_date, dealer_id, car_id, status, car_quantity, total_amount
    """
    values = (new_order_id, order_date, dealer_id, car_id, status, car_quantity, total_amount, order_id)
    cur.execute(query, values)
    conn.commit()
    rows = cur.fetchall()
    cur.close()
    conn.close()
    if not rows:
        return {'Message': f'[{order_id}] Not Found'}
    return {"Message": f'[{order_id}] <-- Order Details updated'}


# -----------------------------------------------------------------------------------------------------------------
# MODIFY ORDER (partial-like, but currently same as full update without changing id)
@router.patch("/modify_order/{order_id}")
def modify_order(order_id, order_date, dealer_id, car_id, status, car_quantity, total_amount):
    conn = get_conn()
    cur = conn.cursor()
    query = """
        UPDATE orders
        SET order_date = %s,
            dealer_id = %s,
            car_id = %s,
            status = %s,
            car_quantity = %s,
            total_amount = %s
        WHERE order_id = %s
        RETURNING order_id, order_date, dealer_id, car_id, status, car_quantity, total_amount
    """
    values = (order_date, dealer_id, car_id, status, car_quantity, total_amount, order_id)
    cur.execute(query, values)
    conn.commit()
    rows = cur.fetchall()
    cur.close()
    conn.close()
    if not rows:
        return {'Message': f'[{order_id}] Not Found'}
    return {"Message": f'[{order_id}] <-- Order Details updated'}


# -----------------------------------------------------------------------------------------------------------------
# DELETE ORDER
@router.delete("/delete_order/{order_id}")
def delete_order(order_id):
    conn = get_conn()
    cur = conn.cursor()
    query = """
        DELETE FROM orders
        WHERE order_id = %s
        RETURNING order_id, order_date, dealer_id, car_id, status, car_quantity, total_amount
    """
    values = (order_id,)  # <-- FIXED: proper 1-element tuple
    cur.execute(query, values)
    conn.commit()
    rows = cur.fetchall()
    cur.close()
    conn.close()
    if not rows:
        return {'Message': f'Order #[{order_id}] Not Found'}
    return {"Message": f"Order [{order_id}] Deleted successfully"}


# -----------------------------------------------------------------------------------------------------------------
# COUNT ORDERS (MATCHES WHAT read_orders() RETURNS)
def count_orders():
    """
    Count only orders that have valid related records,
    using the same joins as read_orders() so the number
    matches what you see in the frontend list.
    """
    conn = get_conn()
    cur = conn.cursor()
    script = """
        SELECT COUNT(DISTINCT o.order_id)
        FROM orders o
        JOIN companies co ON o.company_id = co.company_id
        JOIN cars ca ON o.car_id = ca.car_id
        JOIN dealers d ON o.dealer_id = d.dealer_id;
    """
    cur.execute(script)
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows


# SUM OF ORDERS (ROI) – also based on valid joined orders
def sum_orders():
    conn = get_conn()
    cur = conn.cursor()
    script = """
        SELECT COALESCE(SUM(o.total_amount), 0)
        FROM orders o
        JOIN companies co ON o.company_id = co.company_id
        JOIN cars ca ON o.car_id = ca.car_id
        JOIN dealers d ON o.dealer_id = d.dealer_id;
    """
    cur.execute(script)
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows


# READ ORDERS WITH JOINS (USED BY STREAMLIT FRONTEND)
def read_orders():
    conn = get_conn()
    cur = conn.cursor()
    script = """
        SELECT
            o.order_id,
            o.order_date,
            d.dealer_name,
            d.showroom_name,
            d.dealer_location,
            co.company_name,
            ca.car_model,
            o.status,
            ca.price,
            o.car_quantity,
            o.total_amount
        FROM orders o
        JOIN companies co ON o.company_id = co.company_id
        JOIN cars ca ON o.car_id = ca.car_id
        JOIN dealers d ON o.dealer_id = d.dealer_id;
    """
    cur.execute(script)
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows
