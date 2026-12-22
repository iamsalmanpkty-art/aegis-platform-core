import os
import json
import redis

from flask import Flask, jsonify

app = Flask(__name__)

# Redis connection settings
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))

redis_client = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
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

    order_list = [
        json.loads(order) for order in orders
    ]

    return jsonify({
        "orders": order_list
    })


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )