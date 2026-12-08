def count_digit(number, digit, k=0):
    if number < 0 or not (0 <= digit <= 9):
        return -1
    if number < 10:
        return k + (1 if number == digit else 0)
    if number % 10 == digit:
        k += 1
    return count_digit(number // 10, digit, k)
print(count_digit(707170, 7))
print(count_digit(12121, 1))   
print(count_digit(0, 0))
print(count_digit(1234, 9))    