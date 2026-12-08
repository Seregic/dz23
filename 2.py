def count_numbers(data,k=0):
    if len(data)==0:
        return k
    else:
        if type(data[-1]) is list:
            k = count_numbers(data[-1],k)
            return count_numbers(data[:-1],k)
        else:
            k+=1
            return count_numbers(data[:-1],k)
print(count_numbers([2, [5, 7], [], [9, [1, 3]]]))
print(count_numbers([]))                       
print(count_numbers([[], [[]]]))                
print(count_numbers([1, [2, [3]], 4]))        










            
    