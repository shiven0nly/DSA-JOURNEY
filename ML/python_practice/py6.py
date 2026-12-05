#FUNCTIONS:
def gst(price):
    final_price = price + (price * 0.18)
    return final_price

price = 100
print(price,gst(price))