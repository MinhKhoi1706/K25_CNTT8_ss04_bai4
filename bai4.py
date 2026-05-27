import random

lucky_number = random.randint(1, 99)
print(lucky_number)
is_correct = False
count = 0

while not is_correct:
    count += 1
    guest_number = int(input(f"lượt đoán {count} - nhập số của bạn: "))
    
    if guest_number > lucky_number:
        print('gợi ý: số của bạn lớn hơn số may mắn')
        
    if guest_number < lucky_number:
        print('gợi ý số của bạn nhỏ hơn số may mắn')
        
    if guest_number == lucky_number:
        print("chúc mừng! bạn đã đoán chính xác mã số may mắn")
        is_correct = True
    
    if count == 5:
        print("bạn đã hết lượt chúc may mắn lần sau")
        is_correct = True



  
    