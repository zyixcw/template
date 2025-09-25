from flask import Flask, render_template, request, redirect, url_for
from pydantic import BaseModel
from typing import List
from models import Supplier
import json
import os

app = Flask(__name__)

DATA_FILE = 'data/suppliers.json'

def load_suppliers() -> List[Supplier]:
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            data = json.load(f)
        return [Supplier(**item) for item in data]
    return []

def save_suppliers(suppliers: List[Supplier]):
    with open(DATA_FILE, 'w') as f:
        json.dump([supplier.dict() for supplier in suppliers], f, indent=4)

suppliers: List[Supplier] = load_suppliers()

@app.route('/suppliers', methods=['GET'])
def list_suppliers():
    return render_template('list-suppliers.html', suppliers=suppliers)

@app.route('/add-supplier', methods=['GET', 'POST'])
def add_supplier():
    form_data = {}
    edit_name = request.args.get('edit_name')
    if request.method == 'POST':
        name = request.form.get('name')
        address = request.form.get('address')
        email = request.form.get('email')
        phone = request.form.get('phone')
        supplier = Supplier(name=name, address=address, email=email, phone=phone)
        if edit_name:
            suppliers[:] = [s for s in suppliers if s.name != edit_name]
        suppliers.append(supplier)
        save_suppliers(suppliers)
        return redirect(url_for('list_suppliers'))
    if edit_name:
        supplier = next((s for s in suppliers if s.name == edit_name), None)
        if supplier:
            form_data = supplier.dict()
    return render_template('form-supplier.html', form_data=form_data)

@app.route('/delete-supplier/<name>', methods=['POST'])
def delete_supplier(name):
    suppliers[:] = [s for s in suppliers if s.name != name]
    save_suppliers(suppliers)
    return redirect(url_for('list_suppliers'))

@app.route('/articles', methods=['GET'])
def articles():
    return render_template('articles.html')

if __name__ == '__main__':
    app.run(debug=True)