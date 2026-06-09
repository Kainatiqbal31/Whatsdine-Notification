import time
from db import connect_db
from notifications.manager import send_manager
from notifications.kitchen import send_kitchen
from notifications.triggers import new_order, order_ready, rider_assigned
sheet = connect_db()

print("Connected to WhatsDine_DB")

order_status_tracker = {}

while True:

    orders = sheet.get_all_records()

    for order in orders:

        order_id = order.get("Order_ID")
        status = order.get("Status")

        previous_status = order_status_tracker.get(order_id)

        if previous_status == status:
            continue

        if status == "Pending":

            msg = new_order(order)

            send_manager(msg)
            send_kitchen(msg)

        elif status == "Preparing":

            msg = order_ready(order)

            send_manager(msg)

        elif status == "Dispatched":

            msg = rider_assigned(order)

            send_manager(msg)

        order_status_tracker[order_id] = status

    if len(orders) > 5:
        print("\nPEAK LOAD WARNING")

    time.sleep(10)