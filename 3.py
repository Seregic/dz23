def count_routes(n, blocked,s=0):
    if s >= 0 and s<=15:
        if s in blocked:
            return 0
        if s == n:
            return 1
        return (count_routes(n,blocked,s+1)+count_routes(n, blocked,s+2)+count_routes(n, blocked,s+3))
    else:
        return 0
print(count_routes(3, []))   
print(count_routes(4, [2]))
print(count_routes(3, [1, 2]))  
print(count_routes(0, []))      

