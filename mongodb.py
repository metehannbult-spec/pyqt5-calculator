import pymongo
myclient = pymongo.MongoClient("mongodb+srv://metehan:şifre@cluster0.mdjauec.mongodb.net/node-app")
#myclient = pymongo.MongoClient("mongodb+srv://localhost:27017/")
mydb = myclient["node-app"]
mycollection = mydb["products"]

#product1 = { "name": "samsung s5", "price": 2000 }
#result = mycollection.insert_one(product1)
#print(result)
#print(type(result))
#print(result.inserted_id)
productList = [
    { "ıd":1, "name": "samsung s6", "price": 3000 },
    { "ıd":2, "name": "samsung s7", "price": 4000 },
    { "ıd":3, "name": "samsung s8", "price": 5000 },
    { "ıd":4, "name": "samsung s9", "price": 6000 },
    { "ıd":5, "name": "samsung s10", "price": 7000 }
]
result = mycollection.insert_many(productList)
print(result)