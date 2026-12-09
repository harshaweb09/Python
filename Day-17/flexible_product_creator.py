# Problem statement: Build a function that accepts basic product information, additional features, and optional product metadata. Use argument unpacking to pass data from a list and a dictionary.

def create_product(name,price,*features,**details):
  return {"name":name,"price":price,"features":features,"add_info":details}

features = ["Wireless", "Bluetooth", "Noise Cancellation"]

product_details = {
    "brand": "Sony",
    "warranty": "1 year",
    "color": "Black"
}

print(create_product("sony 521",9999,*features,**product_details))
  
