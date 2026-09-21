a = int(input("Em que ano fazes anos?"))
m = int(input("Em que mes fazes anos?"))
d = int(input("Em que dia fazes anos?"))

at = int(input("Que ano é hoje?"))
mt = int(input("Que mes é?"))
dt = int(input("Que dia é hoje?"))

i = at - a

if m > mt:
    i = i - 1
elif m == mt and d > dt:
    i = i - 1

print("Tens", i, "anos")