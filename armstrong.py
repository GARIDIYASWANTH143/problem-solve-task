num=153
string=str(num)
length=len(string)
print(length)
num1=num
sum=0
while num>0:
    temp=num % 10
    sum+=temp**length
    num=num//10
if sum==num1:
    print("armstrong number")
else:
    print("not a armstrong number")
