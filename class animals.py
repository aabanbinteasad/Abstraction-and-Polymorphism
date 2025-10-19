from abc import ABC , abstractmethod
class Animal(ABC):
    
    def move(self):
        pass

class Human(Animal):
    
    def move(self):
        print("In the Biology language people call me social animal and I can walk and run. I use my intelligence to invent new things and communicate with other humans. \n")

class Snake(Animal):
    
    def move(self):
        print("I am a snake and I can crawl. Some of my species are venomous and can harm other animals and humans while the ret only eat other animals' meat.\n")

class Dog(Animal):

    def move(self):
        print("I can bark and chase the ball to play. Whenever i get angry I bark other animals and humans. \n")

class Lion(Animal):
    
    def move(self):
        print("I can roar and eat rotten flesh of animals. I am the king of the jungle and I don't eat animals hunted by other predators.\n")

H = Human()
H.move()

S = Snake()
S.move()

D = Dog()
D.move()

L = Lion()
L.move()