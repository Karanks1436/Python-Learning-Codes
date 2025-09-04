students=["Ram","Shyam","Kishan","Bajrang","Sita","Radha"]
for student in students:
    if student=="Sita":
        break
    print(student)

print("\n")

for student in students:
    if student=="Kishan":
        continue
    print(student)