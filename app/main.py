from fastapi import FastAPI,HTTPException, status

app=FastAPI()

shipments = {
    1: {"content": "books", "weight": 2.5, "status": "placed"},
    2: {"content": "laptop", "weight": 2.0, "status": "shipped"},
}

#static routes goes over dynamic routes 
@app.get("/shipment")
def get_shipment():
    return{
        "content":"wooden table",
        "status":"in transit",
    }

#path parameter
@app.get("/orders/{id}")
def get_orders(id:int):
    return{
        "order_id":id,
        "customer":"Saahil",
        "product":"macebook m5",
    }


#query parameter 
@app.get("/shipments")
def get_shipment(price_under:int|None =None):

    if price_under is None:
        return{
            {"customer": "Saahil", "product": "esp32", "price": 500},
            {"customer": "Saahil", "product": "macbook m5", "price": 150000},
            {"customer": "Saahil", "product": "car", "price": 1200000},
        }


    if price_under <0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Price must be a positive number"
        )

    if price_under <5000:
        return{
        "customer":"Saahil",
        "product":"esp32",
        }
    elif price_under<=500000:
        return{
            "customer":"Saahil",
            "product":"macbook m5",
        }
    else:
        return{
            "customer":"Saahil",
            "product":"car",
        }

#post method
@app.post("/shipment")
def submit_shipment(product:str,weight:float)-> dict[str, int]:
    new_id = max(shipments.keys()) + 1
    shipments[new_id] = {
        "content": product,
        "weight": weight,
        "status": "placed",
    }

    return {"id": new_id}