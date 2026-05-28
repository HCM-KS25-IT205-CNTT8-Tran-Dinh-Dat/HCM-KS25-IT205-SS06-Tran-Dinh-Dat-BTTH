
price = int(input("Nhập đơn giá sản phẩm: "))
quantity = int(input("Nhập số lượng mua: "))

total_price = 0
total_price = {price} * {quantity}

if total_price >= 1000000:
    total_price = total_price * 0.9
else:
    total_price = total_price * 1


print("Số tiền cuối cùng khách phải thanh toán là: {total_price}")










