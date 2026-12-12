from fastapi import FastAPI

app=FastAPI()


@app.get("/shipment")
def get_shipment():
    return{
        "content":"wooden table",
        "status":"in transit",
    }

@app.get("/orders/{id}")
def get_orders(id:int):
    return{
        "order_id":id,
        "customer":"Saahil",
        "product":"macebook m5",
    }
