def new_order(order):

    return f"""
NEW ORDER RECEIVED

Order ID: {order['Order_ID']}
Customer: {order['Customer_Name']}
Items: {order['Items']}
"""


def order_ready(order):

    return f"""
ORDER READY

Order ID: {order['Order_ID']}
"""


def rider_assigned(order):

    return f"""
RIDER ASSIGNED

Order ID: {order['Order_ID']}
Rider: {order['Rider_Name']}
"""