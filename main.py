# Test case chứng minh lỗi
# STT	Dữ liệu gửi lên	Kết quả hiện tại	Kết quả đúng mong muốn	Lỗi phát hiện
# 1	{"code": "SP001", "name": "Laptop HP", "price": 12000000, "stock": 5}	API vẫn tạo sản phẩm mới với mã SP001	Trả về lỗi HTTP 400: "Mã sản phẩm đã tồn tại"	Không kiểm tra trùng mã sản phẩm
# 2	{"code": "SP002", "name": "Keyboard Razer", "price": 2000000, "stock": 15}	API vẫn tạo sản phẩm mới với mã SP002	Trả về lỗi HTTP 400: "Mã sản phẩm đã tồn tại"	Không kiểm tra trùng mã sản phẩm
# API hiện tại cho phép tạo nhiều sản phẩm có cùng mã code, sai với quy tắc nghiệp vụ.

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

products = [
    {
        "id": 1,
        "code": "SP001",
        "name": "Laptop Dell",
        "price": 15000000,
        "stock": 10
    },
    {
        "id": 2,
        "code": "SP002",
        "name": "Mouse Logitech",
        "price": 350000,
        "stock": 50
    }
]

class ProductCreate(BaseModel):
    code: str
    name: str
    price: float
    stock: int

@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):
    # Kiểm tra trùng mã sản phẩm
    for p in products:
        if p["code"] == product.code:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Mã sản phẩm {product.code} đã tồn tại"
            )
    
    new_product = {
        "id": len(products) + 1,
        "code": product.code,
        "name": product.name,
        "price": product.price,
        "stock": product.stock
    }
    products.append(new_product)
    return {
        "message": "Create product successfully",
        "data": new_product
    }
