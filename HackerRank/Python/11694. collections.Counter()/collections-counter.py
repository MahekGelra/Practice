X=int(input())
shoe_size=list(map(int,input().split()))
N=int(input())
earning=0

for i in range(N):
    size, price = map(int,input().split())
    if size in shoe_size:
        earning+=price
        shoe_size.remove(size)
print(earning)        
