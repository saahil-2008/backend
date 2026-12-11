from fastapi import FastApi

app=FastApi()


@app.get("/shipment")
def get_shipment():
    return{
        "content":"wooden table",
        "status":"in transit",
    }