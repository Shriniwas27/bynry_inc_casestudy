from flask import Flask, jsonify
from datetime import datetime, timedelta
from models import db, Product, Warehouse, Inventory, InventoryTransaction, Supplier, SupplierProduct

app = Flask(__name__)


@app.route("/api/companies/<int:company_id>/alerts/low-stock", methods=['GET'])
def simple_low_stock_alerts(company_id):
    """
    Returns low-stock alerts for all products belonging to the given company.
    
    Logic:
    -----------------------
    1. Fetch all products for the company.
    2. For each product, check inventory levels across all warehouses.
    3. A low-stock alert is triggered when:
         - current_stock < product.threshold
         - AND the product had at least one sale in the last 30 days
    4. We assume "recent sales" = a single sale record within the last 30 days.
    5. We also assume a simple stockout prediction rule:
         - products sell 1 unit per day
         - days_until_stockout = current_stock
    6. Supplier information is optional:
         - If a product has suppliers, we return the first one.
         - If not, supplier = null.
    7. Each alert includes:
         - product info
         - warehouse info
         - current stock
         - threshold
         - days until stockout (simple estimate)
         - supplier info
    8. This version intentionally avoids complex SQL queries and subqueries 
       to keep the code beginner-friendly and easy to read.
    """

    alerts = []

 
    products = Product.query.filter_by(company_id=company_id).all()

    for product in products:

       
        inventories = Inventory.query.filter_by(product_id=product.id).all()

        for inv in inventories:

         
            if inv.quantity >= product.threshold:
                continue

         
            cutoff = datetime.utcnow() - timedelta(days=30)

            recent_sales = InventoryTransaction.query.filter(
                InventoryTransaction.product_id == product.id,
                InventoryTransaction.reason == "sale",
                InventoryTransaction.created_at >= cutoff
            ).first()

          
            if not recent_sales:
                continue

          
            warehouse = Warehouse.query.get(inv.warehouse_id)

         
            supplier_link = SupplierProduct.query.filter_by(product_id=product.id).first()
            supplier = Supplier.query.get(supplier_link.supplier_id) if supplier_link else None

           
            days_until_stockout = inv.quantity

         
            alerts.append({
                "product_id": product.id,
                "product_name": product.name,
                "sku": product.sku,
                "warehouse_id": warehouse.id,
                "warehouse_name": warehouse.name,
                "current_stock": inv.quantity,
                "threshold": product.threshold,
                "days_until_stockout": days_until_stockout,
                "supplier": {
                    "id": supplier.id,
                    "name": supplier.name,
                    "contact_email": supplier.contact_email
                } if supplier else None
            })

   
    return jsonify({
        "alerts": alerts,
        "total_alerts": len(alerts)
    })
