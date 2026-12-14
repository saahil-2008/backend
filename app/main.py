from fastapi import FastAPI,HTTPException, status

app=FastAPI()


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
