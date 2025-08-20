import requests
import csv

url = "https://api.coingecko.com/api/v3/coins/markets"
params = {"vs_currency": "inr", "ids": "bitcoin,ethereum,ripple"}
data = requests.get(url, params=params).json()

with open("crypto.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Symbol", "Price"])  
    for coin in data:
        writer.writerow([coin["id"], coin["symbol"], coin["current_price"]])
        print(coin["id"], coin["symbol"], coin["current_price"])   

print("Crypto data 'crypto.csv' save")
