class Parrot:

    #claas attribbute
    species="Bird"

    #instance attribute
    def __init__(self,name,age):
        self.name=name
        self.age=age

#instative the Parrot class
blu= Parrot("Blu",10)
woo=Parrot("Woo",15)

#acces the class attributes
print("Blu is a {}".format(blu.species))
print("Woo is also a {}".format(woo.species))

#acces the instace attributes
print("{} is {} years old".format(blu.name,blu.age))
print("{} is {} years old".format(woo.name,woo.age))