from flask import Flask, request, jsonify
from inventory import inventory, get_next_id
import requests

app = Flask(__name__)

# ----------------------
# HELPER FUNCTION
# ----------------------

def find_item(item_id):
    return next((item for item in inventory if item["id"] == item_id), None)


# ----------------------
# HOME ROUTE
# ----------------------

@app.route('/')
def home():
    return jsonify({
        "message": "Inventory API is running",
        "routes": [
            "GET /inventory",
            "GET /inventory/<id>",
            "POST /inventory",
            "PATCH /inventory/<id>",
            "DELETE /inventory/<id>",
            "GET /fetch/<barcode>"
        ]
    })


# ----------------------
# CRUD ROUTES
# ----------------------

@app.route('/inventory', methods=['GET'])
def get_inventory():
    return jsonify(inventory), 200


@app.route('/inventory/<int:item_id>', methods=['GET'])
def get_item(item_id):
    item = find_item(item_id)
    if item:
        return jsonify(item), 200
    return jsonify({"error": "Item not found"}), 404


@app.route('/inventory', methods=['POST'])
def add_item():
    data = request.get_json()

    if not data or not data.get("name"):
        return jsonify({"error": "Invalid input"}), 400

    item = {
        "id": get_next_id(),
        "name": data.get("name"),
        "price": data.get("price", 0),
        "stock": data.get("stock", 0),
        "brand": data.get("brand", ""),
        "ingredients": data.get("ingredients", "")
    }

    inventory.append(item)
    return jsonify(item), 201


@app.route('/inventory/<int:item_id>', methods=['PATCH'])
def update_item(item_id):
    item = find_item(item_id)

    if not item:
        return jsonify({"error": "Item not found"}), 404

    data = request.get_json()

    item["price"] = data.get("price", item["price"])
    item["stock"] = data.get("stock", item["stock"])

    return jsonify(item), 200


@app.route('/inventory/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    item = find_item(item_id)

    if not item:
        return jsonify({"error": "Item not found"}), 404

    inventory.remove(item)
    return jsonify({"message": "Item deleted"}), 200


# ----------------------
# EXTERNAL API ROUTE 
# ----------------------

@app.route('/fetch/<barcode>', methods=['GET'])
def fetch_product(barcode):
    url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json"

    try:
        response = requests.get(
            url,
            timeout=10,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        print("STATUS CODE:", response.status_code)
        print("RAW RESPONSE PREVIEW:", response.text[:200])

        # Try parsing JSON safely
        try:
            data = response.json()
        except ValueError:
            return jsonify({"error": "External API returned non-JSON response"}), 404

        # If product not found
        if data.get("status") != 1:
            return jsonify({"error": "Product not found"}), 404

        product = data.get("product", {})

        return jsonify({
            "name": product.get("product_name", "Unknown"),
            "brand": product.get("brands", "Unknown"),
            "ingredients": product.get("ingredients_text", "")
        }), 200

    except requests.exceptions.RequestException as e:
        print("NETWORK ERROR:", e)
        return jsonify({"error": "External API unavailable"}), 404

    except Exception as e:
        print("UNEXPECTED ERROR:", e)
        return jsonify({"error": "Unexpected error"}), 500


# ----------------------
# RUN APP
# ----------------------

if __name__ == '__main__':
    app.run(debug=True)