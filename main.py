from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="My Backend API")

# Enable CORS (so frontend can call this API)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins (change in production)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database models
class User(BaseModel):
    id: Optional[int] = None
    name: str
    email: str
    age: int

class Product(BaseModel):
    id: Optional[int] = None
    name: str
    price: float
    stock: int

# Fake database (in-memory)
users_db = []
products_db = []

# ============ USER ENDPOINTS ============

@app.get("/api/users", response_model=List[User])
def get_users():
    """Get all users"""
    return users_db

@app.post("/api/users", response_model=User)
def create_user(user: User):
    """Create a new user"""
    user.id = len(users_db) + 1
    users_db.append(user)
    return user

@app.get("/api/users/{user_id}", response_model=User)
def get_user(user_id: int):
    """Get a specific user"""
    for user in users_db:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")

@app.put("/api/users/{user_id}", response_model=User)
def update_user(user_id: int, user: User):
    """Update a user"""
    for i, u in enumerate(users_db):
        if u.id == user_id:
            user.id = user_id
            users_db[i] = user
            return user
    raise HTTPException(status_code=404, detail="User not found")

@app.delete("/api/users/{user_id}")
def delete_user(user_id: int):
    """Delete a user"""
    for i, user in enumerate(users_db):
        if user.id == user_id:
            users_db.pop(i)
            return {"message": "User deleted"}
    raise HTTPException(status_code=404, detail="User not found")

# ============ PRODUCT ENDPOINTS ============

@app.get("/api/products", response_model=List[Product])
def get_products():
    """Get all products"""
    return products_db

@app.post("/api/products", response_model=Product)
def create_product(product: Product):
    """Create a new product"""
    product.id = len(products_db) + 1
    products_db.append(product)
    return product

@app.get("/api/products/{product_id}", response_model=Product)
def get_product(product_id: int):
    """Get a specific product"""
    for product in products_db:
        if product.id == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")

# ============ HEALTH CHECK ============

@app.get("/health")
def health_check():
    """Check if API is running"""
    return {"status": "Backend is running!", "version": "1.0"}
