from fastapi import FastAPI,Depends
from models import Product


from datsabase import Session,engine

from sqlalchemy.orm import session

import datsbase_model 

app=FastAPI()

datsbase_model.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "Welcome to the world!"

products=[
Product(id=1,name="phone",description="budget phone",price=99,quantity=10),

Product(id=2,name="iphone",description="fancy smartphone",price=999,quantity=100),

Product(id=3,name="laptop",description="gaming laptop",price=1500,quantity=5),

Product(id=4,name="headphones",description="wireless headphones",price=199,quantity=50),

    
]

def get_db():
    db=Session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db=Session()
    count =db.query(datsbase_model.Product).count
    
    if count==0:
        for product in products:
            db.add(datsbase_model.Product(**product.model_dump()))

        db.commit()

init_db()


@app.get("/products")
def get_all_products(db:session=Depends(get_db)):
    # db=Session()
    # db.query()
    db_products=db.query(datsbase_model.Product).all()
    return db_products

@app.get("/product/{id}")
def product_by_id(id:int,db:session=Depends(get_db)):

    # for product in products:
    #     if product.id ==id :
    #         return product
    db_query=db.query(datsbase_model.Product).filter(datsbase_model.Product.id == id).first()
    if db_query:
     return db_query
    return "NOt able to found"

    

@app.post("/product")
def post_product(product:Product,db:session=Depends(get_db)):
    db_product=db.add(datsbase_model.Product(**product.model_dump()))
    db.commit()
    return db_product
@app.put("/product")
def update_product(id:int,product:Product,db:session=Depends(get_db)):
    # for i  in range(len(products)):
    #     if products[i].id==id:
    #         products[i]=product
    #         return "product added succesfully"
    # return "No Product Found"

     db_query=db.query(datsbase_model.Product).filter(datsbase_model.Product.id == id).first()

     if(db_query):
         db_query.name=product.name
         db_query.description=product.description
         db_query.price=product.price
         db_query.quantity=product.quantity
         db.commit()
         return "updated succesfully"
     else:
         return "no object found"



@app.delete("/product")

def delete_record(id:int,db:session=Depends(get_db)):
    # for i in range(len(products)):
    #     if products[i].id==id:
    #         return "product delted"
    # return "Product not foun"

     db_query=db.query(datsbase_model.Product).filter(datsbase_model.Product.id == id).first()

     if(db_query):
         db.delete(db_query)
         db.commit()
     else:
        return "object Not found"

