def amount(price):
    if(price >= 500_000):
        discount = price * 0.8
    elif(price >= 300_000):
        discount = price * 0.9
    elif(price >= 100_000):
        discount = price * 0.95
    else:
        discount = price
    return int(discount)

def buy_predict(money):
    cup = money // 5500
    remnant = money - (5500 * cup)
    return [cup, remnant]

def year_of_birth(age):
    return f"2022년 기준 {age}살이므로 {2023 - age}년생입니다."

def reverse_an_array(num_list):
    return num_list[::-1]

print(amount(580_000))
print(buy_predict(15_000))
print(year_of_birth(23))
print(reverse_an_array([1, 0, 1, 1, 1, 3, 5]))