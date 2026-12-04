class InvalidAge(Exception):
    def __init__(self,age):
        self.age=age
    def __str__(self):
        return f"Invalid age: {self.age}. Age must be a positive a integer."

if __name__=="__main__":
    try:
        age=int(input("enter your age: "))
        if age<0:
            raise InvalidAge(age)
    except InvalidAge as e:
        print(e)