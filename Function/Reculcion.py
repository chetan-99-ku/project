def show(b):
    if(b==10):
        return
    print(b)
    show(b+1)
show(5)
