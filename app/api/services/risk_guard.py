from fastapi import HTTPException


def validate_order(quantity: float, max_quantity: float = 1000) -> None:
    if quantity <= 0:
        raise HTTPException(status_code=400, detail="quantity must be positive")
    if quantity > max_quantity:
        raise HTTPException(status_code=400, detail="quantity exceeds max allowed")
