class employee:
    def __init__(self):
        print("employee created")
    def __del__(self):
        print("destructor called")
def create_obj():
    print("making object")
    em = employee()
    print("function end")
    return em
messi = create_obj() 
del messi
print("program end")

        