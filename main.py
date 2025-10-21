# class IOString
class IOString():

    def __init__(self):
        self.str1 = ""

    def get_String(self):
        self.str1 = input ("Enter a String: ")

    def print_String(self):
        print("Result is ", self.str1.upper())

str1 = IOString()

str1.get_String()
str1.print_String()

#Employee
class Employee:
    def __init__(self):
        print('Employee created')

    def __del__(self):
        print('Destructor called')

    def Creat_obj()
        print('Making Objects...')
        obj = Employee()
        print('function end...')
        return obj
    print('Calling Creat_obj() function...')
    obj = Creat_obj()
    print('Program End...')
    
#Pair Elements
class PairElements:
    def twoSum(self, nums, target):
        lookup = {}
        for i, num in enumerate(nums):
            if target - num in lookup:
                return (lookup[target - num], i)
            lookup[num] = i

# Taking input
value = int(input("Enter sum for which you want to make this search: "))

# Creating object and calling function
result = PairElements().twoSum((10, 20, 30, 40, 50, 60, 70), value)

if result:
    print("index1=%d, index2=%d" % result)
else:
    print("No such pair found.")