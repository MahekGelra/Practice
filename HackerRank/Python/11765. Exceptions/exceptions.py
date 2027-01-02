t=int(input())

for n in range(t):
        try:
            a,b=map(int,input().split())
            print(a//b)

        except ZeroDivisionError:
            print("Error Code: integer division or modulo by zero")
        except ValueError as v:
            print(f"Error Code: {v}")
