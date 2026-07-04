deposit_account = {
"client_id": "C1025",
"balance": 5000.0,
"currency": "UAH",
"interest_rate": 0.08, # 8% річних
"is_active": True,
"goal" : 5200
}
getbalance = float(deposit_account.get("balance"))
getinterestrate = float(deposit_account.get("interest_rate"))
sumainterest = getbalance*getinterestrate
deposit_account["balance"] = getbalance + sumainterest
deposit_account["last_update_type"] = "interest accrual"
deposit_account["is_active"] = False
print(deposit_account)
if deposit_account["balance"] > deposit_account["goal"]:
    print(f"Рахунок закрито, баланс становить {deposit_account["balance"]}, Дякуємо!")
