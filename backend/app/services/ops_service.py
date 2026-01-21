from app.data.mock_orders import orders, inventory
from app.services.ai_service import generate_summary
from app.services.email_service import send_email

def run_operations_agent():
    alerts = []

    # Process delayed orders
    for order in orders:
        if order["status"] == "delayed":
            send_email(
                order["customer_email"],
                f"Update on your order {order['order_id']}",
                "We apologize for the delay. Your order is being processed."
            )
            alerts.append(f"Delayed order: {order['order_id']}")

    # Check low stock
    for item in inventory:
        if item["stock"] < item["threshold"]:
            alerts.append(f"Low stock alert: {item['item']}")

    # AI-generated summary with error handling
    try:
        summary = generate_summary(orders, inventory)
    except Exception as e:
        summary = f"⚠️ AI summary failed: {str(e)}"

    return {
        "alerts": alerts,
        "summary": summary
    }
