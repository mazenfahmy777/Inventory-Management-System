
from flask import Flask, render_template, request, redirect, url_for, flash
from app.product import Product
from app.inventory import Inventory
from app.database import initialize_database

app = Flask(__name__, template_folder="../templates")
app.secret_key = "inventory_management_secret"
initialize_database()

inventory = Inventory()


@app.route("/")
def home():
    products = inventory.get_all_products()
    return render_template("index.html", products=products)


@app.route("/add", methods=["POST"])
def add_product():
    try:
        product_id = int(request.form["product_id"])
        name = request.form["name"]
        price = float(request.form["price"])
        quantity = int(request.form["quantity"])

        product = Product(product_id, name, price, quantity)
        inventory.add_product(product)

        flash("Product added successfully!", "success")

    except ValueError as error:
        flash(str(error), "error")

    return redirect(url_for("home"))


@app.route("/delete/<int:product_id>", methods=["POST"])
def delete_product(product_id):
    try:
        inventory.remove_product(product_id)
        flash("Product deleted successfully!", "success")
    except ValueError as error:
        flash(str(error), "error")

    return redirect(url_for("home"))



@app.route("/update/<int:product_id>", methods=["POST"])
def update_product(product_id):
    try:
        new_price = float(request.form["price"])
        new_quantity = int(request.form["quantity"])

        inventory.update_product(
            product_id,
            new_price,
            new_quantity
        )

        flash("Product updated successfully!", "success")

    except (ValueError, KeyError) as error:
        flash(str(error), "error")

    return redirect(url_for("home"))
