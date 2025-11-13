rom flask import request, jsonify 
from sqlalchemy.exc import IntegrityError 
from decimal import Decimal, InvalidOperation 
from app import app, db 
from models import Product, Inventory 
 
@app.route('/api/products', methods=['POST']) 
def create_product(): 
    data = request.get_json(force=True) or {} 
     
   
    required_fields = ['name', 'sku', 'price'] 
    missing = [f for f in required_fields if f not in data] 
    if missing: 
        return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400 
 
    warehouse_id = data.get('warehouse_id') 
    initial_qty = data.get('initial_quantity', 0) 
 
    try: 
        price = Decimal(str(data['price'])) 
    except (InvalidOperation, TypeError): 
        return jsonify({"error": "Invalid price format"}), 400 
 
    if Product.query.filter_by(sku=data['sku']).first(): 
        return jsonify({"error": "SKU already exists"}), 409 
 
    try: 
        with db.session.begin(): 
            product = Product( 
                name=data['name'], 
                sku=data['sku'], 
                price=price 
            ) 
            db.session.add(product) 
            db.session.flush()  
             
  
            if warehouse_id: 
                inventory = Inventory( 
                    product_id=product.id, 
                    warehouse_id=warehouse_id, 
                    quantity=initial_qty 
                ) 
                db.session.add(inventory) 
    except IntegrityError as e: 
        db.session.rollback() 
        return jsonify({"error": "Database integrity error", "details": str(e)}), 500 
    except Exception as e: 
        db.session.rollback() 
        return jsonify({"error": "Unexpected error", "details": str(e)}), 500 
 
    return jsonify({ 
        "message": "Product created successfully", 
        "product_id": product.id 
    }), 201