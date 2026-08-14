rent=(int(input("Enter total rent paid by you:")))
food=(int(input("Enter total food paid bill by you:" )))
electricity=(int(input("Total Electricity bill:")))
units=(int(input("Enter total Electricity unity of yours area:" )))
person=(int(input("Enter total person living with you:" )))
total_electricity_bill=electricity*units
print(rent+food+total_electricity_bill//person)