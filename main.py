from fastapi import FastAPI , HTTPException
from pydantic import BaseModel, Field
from sql.store_db import get_connection, add_peoducts

app = FastAPI()
add_peoducts()

class Product(BaseModel):
    name: str = Field(min_length=2)
    description: str = Field(min_length=1)
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)
    category: str = Field(min_length=1)

@app.get("/products")
def get_all_products():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM products")
    Products = cursor.fetchall()
    conn.close()
    return Products


@app.post("/products")
def add_product(product: Product):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO products (name,description, price, quantity, category)VALUES (%s,%s,%s,%s,%s)",
    (product.name,product.description,product.price,product.quantity,product.category))
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return{"message": "Product added successfully", "id": new_id}

@app.get("/products/{id}")
def get_product(id: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM products WHERE id = %s", (id,)) 
    product = cursor.fetchone() 
    conn.close()
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@app.put("/products/{id}")
def update_product(id: int, product: Product):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM products WHERE id = %s", (id,))
    if cursor.fetchone() is None:
        conn.close()
        raise HTTPException(status_code=404, detail="Product not found")
    cursor.execute(
        "UPDATE products SET name=%s, description=%s, price=%s, quantity=%s, category=%s WHERE id=%s",
        (product.name, product.description, product.price, product.quantity, product.category, id)
    )
    conn.commit()
    conn.close()
    return {"message": "Product updated successfully"}


@app.delete("/products/{id}")
def delete_product(id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM products WHERE id = %s", (id,))
    conn.commit()
    deleted = cursor.rowcount
    conn.close()
    if deleted == 0:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"message": "Product deleted successfully"}