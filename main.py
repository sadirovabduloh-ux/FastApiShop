from fastapi import FastAPI
from mysite.database.db import Base, engine
from mysite.api.user import user_router
from mysite.api.category import category_router
from mysite.api.subcategory import subcategory_router
from mysite.api.product import product_router
from mysite.api.product_images import image_router
from mysite.api.review import review_router
from mysite.api.auth import auth_router
from mysite.admin.setup import setup_admin
import uvicorn


shop_app = FastAPI(title="sadirov")

Base.metadata.create_all(bind=engine)

shop_app.include_router(user_router)
shop_app.include_router(category_router)
shop_app.include_router(subcategory_router)
shop_app.include_router(product_router)
shop_app.include_router(image_router)
shop_app.include_router(review_router)
shop_app.include_router(auth_router)
setup_admin(shop_app)

if __name__ == "__main__":
    uvicorn.run(shop_app, host="127.0.0.1", port=8000)