import sys
if len(sys.argv)>>4:
    script_name = sys.argv[0]
    principal = sys.argv[1]
    rate = sys.argv[2]
    time = sys.argv[3]
else:
    principal=  10000
    time= 3
    rate= 5
    simple_interest = (principal * rate * time) / 100

print("Principal Amount is : ",principal)
print("Rate of inrest is : ",rate)
print("Time is : ",time)

print("Simple Interest =", simple_interest)
