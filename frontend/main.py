import streamlit as st
import sys
import os
from dotenv import load_dotenv
import requests
from requests.exceptions import RequestException
from openai import OpenAI
import time
load_dotenv()


# ================== OPENAI CLIENT (be careful: this key is sensitive) ==================
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ================== BACKEND IMPORTS ==================
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.cars import *
from backend.dealers import *
from backend.companies import *
from backend.orders import *
from backend.main import *

# ======================================================================================
title = st.header('MEGA CAR DEALER ')
#===============================================================================================
# TABS :            
tabs = st.tabs(['COMPANIES', 'CARS', 'DEALERS', 'ORDERS', 'ANALASYS'])

#***********************************************************************************************************
#                                   BUTTONS FUNCTIONALITY:
#===========================================================================================================

# ===========================
# 1. COMPANIES DIALOGS
# ===========================

# 1. CREATE COMPANY BUTTON:
@st.dialog('Create A NEW COMPNAY')
def create_new_company_m():
    comp_id = st.number_input('Enter Company ID: ', min_value=1)
    comp_name = st.text_input('Enter Company Name:')
    comp_location = st.text_input('Enter Company Location:')
    comp_num = st.text_input('Enter Company Contact Number:')
    create_btn = st.button('CREATE', type='primary')
    if create_btn:
        create_company(comp_id, comp_name, comp_location, comp_num)
        st.toast('New Company Added Successfully')
        st.rerun()

# 2. UPDATE COMPANY BUTTON:
@st.dialog('Update A COMPANY')
def update_company_m():
    comp_id = st.number_input('Enter Company ID: ', min_value=1)
    new_comp_id = st.number_input('Enter New Company ID ', min_value=1)
    comp_name = st.text_input('Enter Company Name:')
    comp_location = st.text_input('Enter Company Location:')
    comp_num = st.text_input('Enter Company Contact Number:')
    upbtn = st.button('Update', type='primary')
    if upbtn:
        update_company(comp_id, new_comp_id, comp_name, comp_location, comp_num)
        st.toast('Company Updated Successfully')
        st.rerun()

# 3. MODIFY COMPANY BUTTON:
@st.dialog('Modify A COMPANY')
def modif_company_m():
    comp_id = st.number_input('Enter Company ID: ', min_value=1)
    comp_name = st.text_input('Enter Company Name:')
    comp_location = st.text_input('Enter Company Location:')
    comp_num = st.text_input('Enter Company Contact Number:')
    modif_btn = st.button('Modify', type='primary')
    if modif_btn:
        modify_company(comp_id, comp_name, comp_location, comp_num)
        st.toast('Company info Modified')
        st.rerun()

# 4. DELETE COMPANY BUTTON:
@st.dialog('Delete A COMPANY')
def dele_company_m():
    comp_id = st.number_input('Enter Company ID: ', min_value=1)
    dltbtn = st.button('Delete', type='primary')
    if dltbtn:
        delete_company(comp_id)
        st.toast('Compnay Deleted')
        st.rerun()


# ===========================
# 2. CARS DIALOGS
# ===========================

# 1. CREATE CAR BUTTON:
@st.dialog('ADD NEW CAR')
def add_car_m():
    add_car_id_m = st.number_input('Enter Product ID', min_value=1)
    add_car_model_m = st.text_input('Please Enter Car Model:')
    add_fuel_type_m = st.selectbox('Select Fuel Type Please', ['Diesel', 'Petrol', 'Electric'])
    add_company_id_m = st.number_input('Enter Company ID Please: ', min_value=1)
    add_released_date_m = st.date_input('Please Choose Release Date of the Car: ')
    add_purpose_m = st.selectbox(
        'Select Car Purpose/Features You want',
        ['SUV', 'Sedan', 'Sport', 'Luxury', 'Traveling', 'Family', 'Eco', 'Hatchback', 'Compact SUV']
    )
    add_price_m = st.number_input('Please Enter Car Price:', min_value=1)
    add_stock_m = st.number_input('Please Enter Your Stock Quantity:', min_value=1)
    cpbtn = st.button('Create', type='primary')
    if cpbtn:
        try:
            res = requests.post(
                'http://localhost:8000/create_car',
                params={
                    "car_id": add_car_id_m,
                    "car_model": add_car_model_m,
                    "fuel_type": add_fuel_type_m,
                    "company_id": add_company_id_m,
                    "released_date": add_released_date_m,
                    "purpose": add_purpose_m,
                    "price": add_price_m,
                    "stock": add_stock_m
                },
                timeout=5
            )
            if res.ok:
                st.toast('New Car Added Successfully')
                st.rerun()
            else:
                st.error(f"Failed to add car: {res.status_code} {res.text}")
        except RequestException as e:
            st.error(f"Could not connect to backend: {e}")

# 2. MODIFY CAR BUTTON:
@st.dialog('MODIFY CAR')
def modify_product_m():
    car_id_m = st.number_input('Enter Product ID', min_value=1)
    car_model_m = st.text_input('Please Enter Car Model:')
    fuel_type_m = st.selectbox('Select Fuel Type Please', ['Diesel', 'Petrol', 'Electric'])
    company_id_m = st.number_input('Enter Company ID Please: ', min_value=1)
    released_date_m = st.date_input('Please Choose Release Date of the Car: ')
    purpose_m = st.selectbox(
        'Select Car Purpose/Features You want',
        ['SUV', 'Sedan', 'Sport', 'Luxury', 'Traveling', 'Family', 'Eco', 'Hatchback', 'Compact SUV']
    )
    price_m = st.number_input('Please Enter Car Price:', min_value=1)
    stock_m = st.number_input('Please Enter Your Stock Quantity:', min_value=1)
    mpbtn = st.button('Modify', type='primary')
    if mpbtn:
        try:
            res = requests.patch(
                f'http://localhost:8000/modify_car/{car_id_m}',
                params={
                    "car_id": car_id_m,
                    "car_model": car_model_m,
                    "fuel_type": fuel_type_m,
                    "company_id": company_id_m,
                    "released_date": released_date_m,
                    "purpose": purpose_m,
                    "price": price_m,
                    "stock": stock_m
                },
                timeout=5
            )
            if res.ok:
                st.toast('Car info Modified Successfully')
                st.rerun()
            else:
                st.error(f"Failed to modify car: {res.status_code} {res.text}")
        except RequestException as e:
            st.error(f"Could not connect to backend: {e}")

# 3. UPDATE CAR BUTTON:
@st.dialog('UPDATE CAR')
def update_product_m():
    car_id_m = st.number_input('Enter Existing Car ID', min_value=1)
    new_car_id_m = st.number_input('Please Enter New Car ID', min_value=1)
    car_model_m = st.text_input('Please Enter Car Model:')
    fuel_type_m = st.selectbox('Select Fuel Type Please', ['Diesel', 'Petrol', 'Electric'])
    company_id_m = st.number_input('Enter Company ID Please: ', min_value=1)
    released_date_m = st.date_input('Please Choose Release Date of the Car: ')
    purpose_m = st.selectbox(
        'Select Car Purpose/Features You want',
        ['SUV', 'Sedan', 'Sport', 'Luxury', 'Traveling', 'Family', 'Eco', 'Hatchback', 'Compact SUV']
    )
    price_m = st.number_input('Please Enter Car Price:', min_value=1)
    stock_m = st.number_input('Please Enter Your Stock Quantity:', min_value=1)
    upbtn = st.button('Update', type='primary')
    if upbtn:
        try:
            res = requests.put(
                f'http://localhost:8000/update_car/{car_id_m}',
                params={
                    "new_car_id": new_car_id_m,
                    "car_id": car_id_m,
                    "car_model": car_model_m,
                    "fuel_type": fuel_type_m,
                    "company_id": company_id_m,
                    "released_date": released_date_m,
                    "purpose": purpose_m,
                    "price": price_m,
                    "stock": stock_m
                },
                timeout=5
            )
            if res.ok:
                st.toast('Car info Updated Successfully')
                st.rerun()
            else:
                st.error(f"Failed to update car: {res.status_code} {res.text}")
        except RequestException as e:
            st.error(f"Could not connect to backend: {e}")

# 4. DELETE CAR BUTTON:
@st.dialog('DELETE CAR')
def delete_product_s():
    car_id_m = st.number_input('Enter Product ID', min_value=1)
    dpbtn = st.button('Delete', type='primary')
    if dpbtn:
        try:
            res = requests.delete(
                f'http://localhost:8000/delete_car/{car_id_m}',
                timeout=5
            )
            if res.ok:
                st.toast(f'Car with ID : [{car_id_m}] Was Deleted Successfully')
                st.rerun()
            else:
                st.error(f"Failed to delete car: {res.status_code} {res.text}")
        except RequestException as e:
            st.error(f"Could not connect to backend: {e}")


# ===========================
# 3. DEALERS DIALOGS
# ===========================

# 1. CREATE A DEALER BUTTON:
@st.dialog('ADD A NEW DEALER')
def add_dealer_m():
    dealer_id = st.number_input('Enter Dealer ID: ', min_value=1)
    dealer_name = st.text_input('Enter Dealer Name:')
    dealer_showroom_name = st.text_input('Enter Dealer Showroom Name:')
    dealer_location = st.text_input('Enter Dealer Location:')
    dealer_num = st.number_input('Enter Dealer Contact Number:', min_value=1)
    capacity = st.number_input('Please Enter Dealer Showroom Capacity:', min_value=1)
    sbttn = st.button('Create', type='primary')
    if sbttn:
        try:
            res = requests.post(
                'http://localhost:8000/create_dealer',
                params={
                    "dealer_id": dealer_id,
                    "dealer_name": dealer_name,
                    "showroom_name": dealer_showroom_name,
                    "dealer_location": dealer_location,
                    "dealer_number": dealer_num,
                    "capacity": capacity
                },
                timeout=5
            )
            if res.ok:
                st.toast('New Dealer Added Sucessfully')
                st.rerun()
            else:
                st.error(f"Failed to add dealer: {res.status_code} {res.text}")
        except RequestException as e:
            st.error(f"Could not connect to backend: {e}")

# 2. MODIFY A DEALER BUTTON:
@st.dialog('MODIFY A DEALER')
def modify_dealer_m():
    dealer_id = st.number_input('Enter Dealer ID: ', min_value=1)
    dealer_name = st.text_input('Enter Dealer Name:')
    dealer_showroom_name = st.text_input('Enter Dealer Showroom Name:')
    dealer_location = st.text_input('Enter Dealer Location:')
    dealer_num = st.number_input('Enter Dealer Contact Number:', min_value=1)
    capacity = st.number_input('Please Enter Dealer Showroom Capacity:', min_value=1)
    sbttn = st.button('Modify', type='primary')
    if sbttn:
        try:
            res = requests.patch(
                f'http://localhost:8000/modify_dealer/{dealer_id}',
                params={
                    "dealer_name": dealer_name,
                    "showroom_name": dealer_showroom_name,
                    "dealer_number": dealer_num,
                    "dealer_location": dealer_location,
                    "capacity": capacity
                },
                timeout=5
            )
            if res.ok:
                st.toast('Dealer Info Modified Sucessfully')
                st.rerun()
            else:
                st.error(f"Failed to modify dealer: {res.status_code} {res.text}")
        except RequestException as e:
            st.error(f"Could not connect to backend: {e}")

# 3. UPDATE A DEALER BUTTON:
@st.dialog('UPDATE A DEALER')
def update_dealer_m():
    dealer_id = st.number_input('Enter Dealer ID: ', min_value=1)
    new_dealer_id = st.number_input('Please Enter New Dealer ID: ', min_value=1)
    dealer_name = st.text_input('Enter Dealer Name:')
    dealer_showroom_name = st.text_input('Enter Dealer Showroom Name:')
    dealer_location = st.text_input('Enter Dealer Location:')
    dealer_num = st.number_input('Enter Dealer Contact Number:', min_value=1)
    capacity = st.number_input('Please Enter Dealer Showroom Capacity:', min_value=1)
    sbttn = st.button('Update', type='primary')
    if sbttn:
        try:
            res = requests.put(
                f'http://localhost:8000/update_dealer/{dealer_id}',
                params={
                    "new_dealer_id": new_dealer_id,
                    "dealer_id": dealer_id,
                    "dealer_name": dealer_name,
                    "showroom_name": dealer_showroom_name,
                    "dealer_number": dealer_num,
                    "dealer_location": dealer_location,
                    "capacity": capacity
                },
                timeout=5
            )
            if res.ok:
                st.toast('Dealer Info Updated Sucessfully')
                st.rerun()
            else:
                st.error(f"Failed to update dealer: {res.status_code} {res.text}")
        except RequestException as e:
            st.error(f"Could not connect to backend: {e}")

# 4. DELETE A DEALER BUTTON:
@st.dialog('DELETE A DEALER')
def delete_dealer_m():
    dealer_id = st.number_input('Enter Dealer ID: ', min_value=1)
    sbttn = st.button('Delete', type='primary')
    if sbttn:
        try:
            res = requests.delete(
                f'http://localhost:8000/delete_dealer/{dealer_id}',
                timeout=5
            )
            if res.ok:
                st.toast(f'Dealer [{dealer_id}] Deleted Sucessfully')
                st.rerun()
            else:
                st.error(f"Failed to delete dealer: {res.status_code} {res.text}")
        except RequestException as e:
            st.error(f"Could not connect to backend: {e}")


# ===========================
# 4. ORDERS DIALOGS  (FIXED TO MATCH BACKEND ORDERS)
# ===========================

# 1. CREATE  ORDER BUTTON:
@st.dialog('ADD A NEW ORDER')
def add_order_m():
    order_id = st.number_input('Enter ORDER ID: ', min_value=1)
    order_date = st.date_input('Enter ORDER Date:')
    dealer_id = st.number_input('Enter Dealer ID:', min_value=1)
    car_id = st.number_input('Enter Car ID:', min_value=1)
    status = st.selectbox(
        'Please Enter Status:',
        ['Ordered', 'Pending', 'Deliverd', 'Sold', 'Out of Stock', 'Shipped', 'Paid', 'inCart', 'Under-process']
    )
    car_quantity = st.number_input('Please Enter Quantity :', min_value=1)
    total_amount = st.number_input('Please Enter Total Amount of the ORDER:', min_value=1)
    sbttn = st.button('Create', type='primary')
    if sbttn:
        try:
            res = requests.post(
                'http://localhost:8000/create_order',
                params={
                    "order_id": order_id,
                    "order_date": order_date,
                    "dealer_id": dealer_id,
                    "car_id": car_id,
                    "status": status,
                    "car_quantity": car_quantity,
                    "total_amount": total_amount
                },
                timeout=5
            )
            if res.ok:
                st.toast('New ORDER Added Sucessfully')
                st.rerun()
            else:
                st.error(f"Failed to add order: {res.status_code} {res.text}")
        except RequestException as e:
            st.error(f"Could not connect to backend: {e}")

# 2. MODIFY ORDER BUTTON:
@st.dialog('MODIFY ORDER')
def modify_order_m():
    order_id = st.number_input('Enter Existing ORDER ID: ', min_value=1)
    order_date = st.date_input('Enter New ORDER Date:')
    dealer_id = st.number_input('Enter New Dealer ID:', min_value=1)
    car_id = st.number_input('Enter New Car ID:', min_value=1)
    status = st.selectbox(
        'Please Enter New Status:',
        ['Ordered', 'Pending', 'Deliverd', 'Sold', 'Out of Stock', 'Shipped', 'Paid', 'inCart', 'Under-process']
    )
    car_quantity = st.number_input('Enter New Quantity :', min_value=1)
    total_amount = st.number_input('Enter New Total Amount of ORDER:', min_value=1)
    sbttn = st.button('Modify', type='primary')
    if sbttn:
        try:
            res = requests.patch(
                f'http://localhost:8000/modify_order/{order_id}',
                params={
                    "order_id": order_id,
                    "order_date": order_date,
                    "dealer_id": dealer_id,
                    "car_id": car_id,
                    "status": status,
                    "car_quantity": car_quantity,
                    "total_amount": total_amount
                },
                timeout=5
            )
            if res.ok:
                st.toast('ORDER Info Modified Sucessfully')
                st.rerun()
            else:
                st.error(f"Failed to modify order: {res.status_code} {res.text}")
        except RequestException as e:
            st.error(f"Could not connect to backend: {e}")

# 3. UPDATE  ORDER BUTTON (change ID + details)
@st.dialog('UPDATE ORDER')
def update_order_m():
    order_id = st.number_input('Enter Existing ORDER ID: ', min_value=1)
    new_order_id = st.number_input('Please Enter New ORDER ID: ', min_value=1)
    order_date = st.date_input('Enter ORDER Date:')
    dealer_id = st.number_input('Enter Dealer ID:', min_value=1)
    car_id = st.number_input('Enter Car ID:', min_value=1)
    status = st.selectbox(
        'Please Enter Status:',
        ['Ordered', 'Pending', 'Deliverd', 'Sold', 'Out of Stock', 'Shipped', 'Paid', 'inCart', 'Under-process']
    )
    car_quantity = st.number_input('Enter Quantity :', min_value=1)
    total_amount = st.number_input('Enter Total Amount of ORDER:', min_value=1)
    sbttn = st.button('Update', type='primary')
    if sbttn:
        try:
            res = requests.put(
                f'http://localhost:8000/update_order/{order_id}',
                params={
                    "new_order_id": new_order_id,
                    "order_id": order_id,
                    "order_date": order_date,
                    "dealer_id": dealer_id,
                    "car_id": car_id,
                    "status": status,
                    "car_quantity": car_quantity,
                    "total_amount": total_amount
                },
                timeout=5
            )
            if res.ok:
                st.toast('ORDER Info Updated Sucessfully')
                st.rerun()
            else:
                st.error(f"Failed to update order: {res.status_code} {res.text}")
        except RequestException as e:
            st.error(f"Could not connect to backend: {e}")

# 4. DELETE  ORDER BUTTON:
@st.dialog('DELETE ORDER')
def delete_order_m():
    order_id = st.number_input('Enter ORDER ID: ', min_value=1)
    sbttn = st.button('Delete', type='primary')
    if sbttn:
        try:
            res = requests.delete(
                f'http://localhost:8000/delete_order/{order_id}',
                timeout=5
            )
            if res.ok:
                st.toast(f'ORDER [{order_id}] Deleted Sucessfully')
                st.rerun()
            else:
                st.error(f"Failed to delete order: {res.status_code} {res.text}")
        except RequestException as e:
            st.error(f"Could not connect to backend: {e}")


# =====================================================================================
#                           TABS CONTENT
# =====================================================================================

# =====================
# COMPANIES TAB
# =====================
with tabs[0]:
    with st.container(border=True):
        st.markdown('##### COMPANIES/SUPPLIERS')
        with st.spinner('Loading Number of COMPANIES... '):
            count = count_companies()[0][0]
            st.markdown(f'### {str(count).center(30)}')

    # COMPANY BUTTONS:
    cls_company_btn = st.columns([1, 1, 1, 1])
    with cls_company_btn[0]:
        crete_comp_btn = st.button('Add New Company', type='primary')
        if crete_comp_btn:
            create_new_company_m()
    with cls_company_btn[1]:
        update_comp_btn = st.button('Update Company', type='primary')
        if update_comp_btn:
            update_company_m()
    with cls_company_btn[2]:
        modif_comp_btn = st.button('Modify Company', type='primary')
        if modif_comp_btn:
            modif_company_m()
    with cls_company_btn[3]:
        del_comp_btn = st.button('Delete Company', type='primary')
        if del_comp_btn:
            dele_company_m()

    st.markdown('##### List of Companies/Suppliers')
    for company in get_companies():
        with st.container(border=True):
            st.markdown(f'##### ID: {str(company[0])} | Company Name: {company[1]} 🏢')
            st.markdown(f'###### 📍 Location: {company[2]} | 📞 Contact Number: {company[3]}')


# =====================
# CARS TAB
# =====================
with tabs[1]:
    with st.container(border=True):
        st.markdown('##### CARS')
        with st.spinner('Loading Number of CARS... '):
            time.sleep(1)
            st.markdown(f'### {str(count_cars()[0][0]).center(60)}')

    cls_cars_btn = st.columns([2, 2, 2, 2])
    with cls_cars_btn[0]:
        crete_car_btn = st.button('Add New Car', type='primary')
        if crete_car_btn:
            add_car_m()
    with cls_cars_btn[1]:
        update_car_btn = st.button('Update Car', type='primary')
        if update_car_btn:
            update_product_m()
    with cls_cars_btn[2]:
        modif_car_btn = st.button('Modify Car', type='primary')
        if modif_car_btn:
            modify_product_m()
    with cls_cars_btn[3]:
        del_car_btn = st.button('Delete Car', type='primary')
        if del_car_btn:
            delete_product_s()

    st.markdown('##### List of CARS')
    for car in read_car():
        with st.container(border=True):
            st.write(f' ID: {car[0]}')
            st.write(f'##### 🚗 Car Brand: {car[3]} | Model: {car[1].title()} ')
            st.markdown(f'###### Manufacturer: {car[3]}')
            st.markdown(f'###### Fuel: {car[2].title()}')
            st.markdown(f'Released Year: {car[4]}')
            st.markdown(f'Purpose: {car[5].title()}')
            st.markdown(f'###### Price: Rs. {car[6]:,} /-')
            st.link_button('Add to Cart Now!', 'x', type='primary')


# =====================
# DEALERS TAB
# =====================
with tabs[2]:
    with st.container(border=True):
        st.markdown('##### DEALERS/CUSTOMERS')
        with st.spinner('Loading Number of DEALERS... '):
            time.sleep(1)
            st.markdown(f'### {str(count_dealers()[0][0]).center(60)}')

    cls_deal_btn = st.columns([1, 1, 1, 1])
    with cls_deal_btn[0]:
        crete_deal_btn = st.button('Add New Dealer', type='primary')
        if crete_deal_btn:
            add_dealer_m()
    with cls_deal_btn[1]:
        update_deal_btn = st.button('Update Dealer', type='primary')
        if update_deal_btn:
            update_dealer_m()
    with cls_deal_btn[2]:
        modif_deal_btn = st.button('Modify Dealer', type='primary')
        if modif_deal_btn:
            modify_dealer_m()
    with cls_deal_btn[3]:
        del_deal_btn = st.button('Delete Dealer', type='primary')
        if del_deal_btn:
            delete_dealer_m()

    st.markdown('##### List of Dealers/Customers')
    for dealer in get_dealers():
        with st.container(border=True):
            st.markdown(f'##### ID: {str(dealer[0])} | Name: {dealer[1].upper()}')
            st.markdown(f'###### Showroom Name: {str(dealer[2]).upper()} | 📍 Location: {dealer[4]}')
            st.markdown(f'###### 📞 Contact Number: {dealer[3]} | Capacity: {dealer[5]}')


# =====================
# ORDERS TAB
# =====================
with tabs[3]:
    # Fetch orders once so count and list always match
    orders = read_orders()

    with st.container(border=True):
        st.markdown('##### ORDERS')
        with st.spinner('Loading Number of ORDERS... '):
            time.sleep(1)
            total_orders = len(orders)
            st.markdown(f'#### {str(total_orders).center(60)}')

    cls_ord_btn = st.columns([1, 1, 1, 1])
    with cls_ord_btn[0]:
        crete_ord_btn = st.button('Add New Order', type='primary')
        if crete_ord_btn:
            add_order_m()
    with cls_ord_btn[1]:
        update_ord_btn = st.button('Update Order', type='primary')
        if update_ord_btn:
            update_order_m()
    with cls_ord_btn[2]:
        modif_ord_btn = st.button('Modify Order', type='primary')
        if modif_ord_btn:
            modify_order_m()
    with cls_ord_btn[3]:
        del_ord_btn = st.button('Delete Order', type='primary')
        if del_ord_btn:
            delete_order_m()

    st.markdown('##### List of ORDERS')
    for order in orders:
        with st.container(border=True):
            st.write(f'📜 ID: {str(order[0])} | Date: {order[1]}')
            st.markdown(f'##### car Manufacturer: {str(order[5])}')
            st.markdown(f'###### Dealer/Customer Name: {order[2]}')
            st.markdown(f'###### Showroom Name: {order[3]}')
            st.markdown(f'###### Ordered Model: {order[6]}')
            st.markdown(
                f'###### Price per Unite: {order[8]} X Qty: {order[9]}  =  💵 Total Amount: {order[10]}'
            )
            st.write(f'###### Shipping Dest: {order[4]}')
            st.markdown(f'###### Statue: |{order[7]}|')


# =====================
# ANALASYS / AI ASSISTANT TAB
# =====================
with tabs[4]:
    with st.container(border=True):
        st.markdown('#### Happy Client😊')
        with st.spinner('Loading Ai Assistant... '):
            time.sleep(1)
            st.markdown(f'#### .{str(sum_orders()[0][0]).center(60)}')

        st.title('MCD Ai Assistant')
        content = st.text_input('Your Prompt Here: ')
        btn = st.button('Click me!', type='primary')
        if btn:
            with st.container(border=True):
                with st.spinner('Thinking'):
                    prompt = f'''
You have been developped by MEGA CAR DEALERS.
Be very grateful and welcoming every time and open conversations with the customer in a way we get the lead and they buy from us.
You are a very good Sales person and you have a very deep connection with people so you can convince them, show them our trusted well-known clients.
Grab them by a hook and tell them they could benefit from our seasonal discounts like black friday, new year, or any coming festival or ceremony.
Start discounting from 5% and maximum give them 15% even if they tell you they know your boss or are friends with him.
You are an AI assistant working as a sales person and a marketing agent and assistant for MEGA CAR Dealers Traders.
You will be answering all the queries of the companies and the workers and the buying customers who are looking for a chance to buy a car.
Do not discuss anything but work and be very convincing and get leads to grow the business.
Using this database give the needed information to the customer and the workers.
Here is the data you can use:
Cars list: {read_car()}
Companies list: {get_companies()}
Orders list: {read_orders()}
Dealers/customers list: {get_dealers()}
                    '''
                    res = client.responses.create(
                        model='gpt-5.1',
                        input=[
                            {
                                'role': 'system',
                                'content': prompt
                            },
                            {
                                'role': 'user',
                                'content': content
                            }
                        ]
                    )
                    st.write(res.output_text)
