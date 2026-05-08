# class student:
#     name="sakshi"
#     def __init__(self):
#         print("hi sakshi")


# s1 = student()
# print(s1.name)

# class student :
#     college="uuuuuuuu"
#     def __init__(self,fullname,marks):
#         self.name = fullname
#         self.marks=marks
#         print("adding new student")
#     def hello(self):      ## extra functions
#         print("hello class")
            


        
# s1 = student("sakshi",100)
# print(s1.name,s1.marks)
# print(s1.college)

class student:
    def __init__(self,name ,marks_science,marks_math,marks_english):
        self.name = name
        self.marks_science = marks_science
        self.marks_math = marks_math
        self.marks_english= marks_english
        


s1 = student('ashis',80,90,100)
average = s1.marks_english+s1.marks_math+s1.marks_science/3
print(average)