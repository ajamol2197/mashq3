
# 1
x = int(input("1-son: "))
y = int(input("2-son: "))
z = int(input("3-son: "))
print("Eng katta son:", max(x, y, z))


# 2
year = int(input("Yilni kiriting: "))
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
print("Kabisa yili")
else:
print("Oddiy yil")


# 3
q1 = int(input("1-son: "))
q2 = int(input("2-son: "))
q3 = int(input("3-son: "))
print("Eng kichik son:", min(q1, q2, q3))


# 4
k = int(input("Raqam (0-1): "))
if k == 0:
print("0")
elif k == 1:
print("1")
else:
print("Boshqa raqam")


# 5
t1 = int(input("To'rtburchak tomoni 1: "))
t2 = int(input("To'rtburchak tomoni 2: "))
print("Kvadrat" if t1 == t2 else "To'rtburchak")


#6
m = int(input("Son kiriting: "))
print("Kichik yoki teng 100" if m <= 100 else "Katta")
