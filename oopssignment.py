#Task 1: create the class

#create a class called student
#with the following attributes:fullnama,courase
#age , feesPaid




#Task 2 : create multiple objects
#Create at least three student objects
#from the same class with different values
#and display the same information

#Class is a blueprint of an object
#Object is an instance of a class


class Student :
    #Attributes
    name = "mark"
    age = 18
    gender ="male"
    course ="MIT"

    #Behaviour/Functions
    def study(self):
        print("Student is busy at school")


student1 = Student()   #Creating an object
student1.study()
(student1.name.age.course.gender)

student2 = Student()
student2.study()

student3 =Student()
print(student3.name.age.course.gender)



