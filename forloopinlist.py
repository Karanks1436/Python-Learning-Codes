marks=[95,90,100]
# for score in marks:
#     print(score)

# marks.append(99)
marks.insert(0,99)
# print(marks)
# print(100 in marks)
# print(len(marks))

i=0
while i<len(marks):
    print(marks[i])
    i+=1

marks.clear()
print(marks)