from flask import Flask, jsonify, request

app = Flask(__name__)

orders = []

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

@app.route("/orders", methods=["GET", "POST"])
def manage_orders():

    if request.method == "POST":

        order = request.json

        orders.append(order)

        return jsonify({
            "message": "Order created",
            "order": order
        }), 201

    return jsonify({
        "orders": orders
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)