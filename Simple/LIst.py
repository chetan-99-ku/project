
student=["chetan",45,"kanaujiya"]
print(student)
student.pop()
print(student)
student.append("karnpur")
print(student)
student.insert(1,"full")
student.reverse()
student.remove(45)
stu=student.copy()
student.clear()
print(student)

print(stu)
print(stu.count("full"))
x=21
def outer():
    print(x)
    x = 20
    def ino():
        print(x)
    inner()

outer()
