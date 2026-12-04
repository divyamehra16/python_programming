'''if __name__=="__main__":        
# main-guard --> use to guard your code --> if you have imported some other modules'''

class Student:
    pass

if __name__=="__main__":
    s1=Student()
    s2=Student()
    print(s1==s2)
    print(s1 is s2)     # distinct object
    print(type(s1),type(s2))
