class Employee:
    def __lnit__(self):
        print('Emplyee created')
    def __del__(self):
        print("Destructor called")


def Create_obj():
    print('Making Object...')
    obj = Employee()
    print('function end...')
    return obj

print('Calling Creat_obj() function...')
obj = Create_obj()
print('Program End...')