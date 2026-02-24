price = 6700          
paid = 10000
change = (paid-price)
coin1000=(change)//1000
remaining = (change) %1000
coin500 = (remaining) //500
remaining = (remaining) %500
coin200 = (remaining )// 200
remaining = (remaining) %200
coin100 = (remaining) //100
print("The price of the item is",price,"shillings and the change is",change,"shillings")
print("And Here is the change that uses the fewest coins:\n")
print("1000 shillings:", coin1000)
print("500 shillings:", coin500)
print("200 shillings:", coin200)
print("100 shillings:", coin100)


