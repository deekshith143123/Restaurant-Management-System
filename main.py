from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# -----------------------------
# Model
# -----------------------------

class MenuItem(BaseModel):
    Item_ID: int
    Item_Name: str
    Category: str
    Price: float
    Availability: str

# -----------------------------
# Temporary Database
# -----------------------------

menu = [
    {
        "Item_ID": 1,
        "Item_Name": "Veg Biryani",
        "Category": "Main Course",
        "Price": 180.0,
        "Availability": "Available"
    },
    {
        "Item_ID": 2,
        "Item_Name": "Chicken Biryani",
        "Category": "Main Course",
        "Price": 250.0,
        "Availability": "Available"
    },
    {
        "Item_ID": 3,
        "Item_Name": "Paneer Tikka",
        "Category": "Starter",
        "Price": 200.0,
        "Availability": "Available"
    },
    {
        "Item_ID": 4,
        "Item_Name": "French Fries",
        "Category": "Starter",
        "Price": 120.0,
        "Availability": "Available"
    },
    {
        "Item_ID": 5,
        "Item_Name": "Chocolate Ice Cream",
        "Category": "Dessert",
        "Price": 90.0,
        "Availability": "Available"
    },
    {
        "Item_ID": 6,
        "Item_Name": "Cold Coffee",
        "Category": "Beverage",
        "Price": 110.0,
        "Availability": "Available"
    }
]

# -----------------------------
# View All Items
# -----------------------------

@app.get("/Restaurant_Management_System")
def get_items():
    return menu

# -----------------------------
# Add Item
# -----------------------------

@app.post("/Restaurant_Management_System")
def add_item(item: MenuItem):

    for i in menu:
        if i["Item_ID"] == item.Item_ID:
            raise HTTPException(status_code=400, detail="Item ID already exists")

    menu.append(item.dict())

    return {"message": "Item Added Successfully"}

# -----------------------------
# Update Item
# -----------------------------

@app.put("/Restaurant_Management_System/{item_id}")
def update_item(item_id: int, item: MenuItem):

    for index, data in enumerate(menu):

        if data["Item_ID"] == item_id:

            menu[index] = item.dict()

            return {"message": "Item Updated Successfully"}

    raise HTTPException(status_code=404, detail="Item Not Found")

# -----------------------------
# Delete Item
# -----------------------------

@app.delete("/Restaurant_Management_System/{item_id}")
def delete_item(item_id: int):

    for data in menu:

        if data["Item_ID"] == item_id:

            menu.remove(data)

            return {"message": "Item Deleted Successfully"}

    raise HTTPException(status_code=404, detail="Item Not Found")