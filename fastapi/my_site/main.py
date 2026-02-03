from fastapi import FastAPI
import uvicorn
from my_site.api import user, category, product, product_image, review, sub_category, auth
from my_site.admin.setup import setup_admin
store_app = FastAPI(title='Store Site')

store_app.include_router(user.user_router)
store_app.include_router(category.category_router)
store_app.include_router(product.product_router)
store_app.include_router(product_image.productimage_router)
store_app.include_router(review.review_router)
store_app.include_router(sub_category.subcategory_router)
store_app.include_router(auth.auth_router)
setup_admin(store_app)


if __name__ == '__main__':
    uvicorn.run(store_app, host='127.0.0.1', port=8008)