#  Book Class with Encapsulation
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.__pages = pages   # private attribute (encapsulation)
    
    # Getter
    def get_pages(self):
        return self.__pages
    
    # Setter
    def set_pages(self, new_pages):
        if new_pages > 0:
            self.__pages = new_pages
            print(f"Pages updated to {new_pages}.")
        else:
            print("Page count must be greater than 0.")

    def read(self):
        print(f"📖 Reading '{self.title}' by {self.author}...")

    def __str__(self):
        return f"'{self.title}' by {self.author} ({self.__pages} pages)"


# ------------------- Vehicle Base Class -------------------
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def move(self):  # to be overridden (polymorphism)
        print("The vehicle is moving...")
    
    def __str__(self):
        return f"{self.brand} {self.model}"


# Child Class: Car
class Car(Vehicle):
    def move(self):   # Polymorphism
        print(f"{self.brand} {self.model} is 🚗 driving on the road!")


# Child Class: Plane
class Plane(Vehicle):
    def move(self):   # Polymorphism
        print(f"{self.brand} {self.model} is ✈️ flying in the sky!")


# Child Class: Bicycle
class Bicycle(Vehicle):
    def move(self):   # Polymorphism
        print(f"{self.brand} {self.model} is 🚲 cycling down the street!")


# ------------------- Program Execution -------------------
if __name__ == "__main__":
    # Book Example
    book1 = Book("Things Fall Apart", "Chinua Achebe", 224)
    print(book1)
    book1.read()
    book1.set_pages(220)
    print("Total pages:", book1.get_pages())

    print("\n--- Vehicle Examples ---")
    # Vehicle Examples
    car = Car("Toyota", "Corolla")
    plane = Plane("Boeing", "737")
    bike = Bicycle("Giant", "Escape 3")

    # Polymorphism in action
    vehicles = [car, plane, bike]
    for v in vehicles:
        print(v)
        v.move()