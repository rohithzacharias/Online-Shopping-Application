
from flask import Flask, jsonify, request

app = Flask(__name__)

products = [
    {"id": 1, "name": "Laptop", "price": 55000},
    {"id": 2, "name": "Headphones", "price": 2000},
    {"id": 3, "name": "Keyboard", "price": 1500},
    {"id": 4, "name": "Mouse", "price": 800}
]

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Online Shopping Application",
        "status": "Running"
    })

@app.route("/products", methods=["GET"])
def get_products():
    return jsonify(products)

@app.route("/cart", methods=["POST"])
def add_to_cart():
    data = request.get_json(silent=True) or {}

    product_id = data.get("product_id")
    quantity = data.get("quantity", 1)

    if not isinstance(product_id, int) or not isinstance(quantity, int):
        return jsonify({"error": "Invalid product ID or quantity"}), 400

    if quantity < 1:
        return jsonify({"error": "Quantity must be positive"}), 400

    product = next(
        (p for p in products if p["id"] == product_id),
        None
    )

    if product is None:
        return jsonify({"error": "Product not found"}), 404

    total = product["price"] * quantity

    return jsonify({
        "product": product["name"],
        "quantity": quantity,
        "total_price": total,
        "message": "Item added to cart successfully"
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
