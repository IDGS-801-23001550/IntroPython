a = 3 
b = 4
i = 0
sum = 0
tem = ""

while i < b:
    i+=1

    sum = sum + a

    if i==b:
        tem+=str(a)+("=")
    else:
        tem+=str(a)+("+")
        
print(tem, sum)
    