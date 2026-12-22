from flask import Flask, jsonify
import redis
import json

app = Flask(__name__)

# Connect to Redis
redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

@app.route("/")
def home():
    return jsonify({
        "application": "Aegis Platform",
        "status": "running"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    })

@app.route("/create-demo-order")
def create_demo_order():

    order = {
        "order_id": redis_client.llen("orders") + 1,
        "product": "Laptop"
    }

    redis_client.rpush(
        "orders",
        json.dumps(order)
    )

    return jsonify({
        "message": "Demo order created",
        "order": order
    })

@app.route("/orders")
def get_orders():

    orders = redis_client.lrange(
        "orders",
        0,
        -1
    )

    order_list = []

    for order in orders:
        order_list.append(
            json.loads(order)
        )

    return jsonify({
        "orders": order_list
    })

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )