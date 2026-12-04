from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.database import (
    create_product,
    update_product,
    delete_product,
    get_product,
    get_products,
    init_db,
)


class ProductCreate(BaseModel):
    name: str = Field(min_length=1)
    price: float = Field(ge=0)


init_db()

app = FastAPI()


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/products")
def products():
    return get_products()


@app.get("/products/{product_id}")
def product_by_id(product_id: int):
    product = get_product(product_id)

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Товар не найден",
        )

    return product


@app.post("/products", status_code=201)
def add_product(product: ProductCreate):
    return create_product(product.name, product.price)

@app.delete("/products/{product_id}")
def remove_product(product_id: int):
    deleted = delete_product(product_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Товар не найден",
        )

    return {"message": "Товар удалён"}

@app.put("/products/{product_id}")
def edit_product(product_id: int, product: ProductCreate):
    updated = update_product(
        product_id,
        product.name,
        product.price,
    )

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Товар не найден",
        )

    return {
        "id": product_id,
        "name": product.name,
        "price": product.price,
    }