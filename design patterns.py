class Pasta:
    def __init__(self):
        self.type = None
        self.sauce = None
        self.topping = None
        self.dressing = None

    def __str__(self):
        return f"{self.type}, {self.sauce}, {self.topping}, {self.dressing}"
class PastaBuilder:
    def __init__(self):
        self.pasta = Pasta()
    def get_pasta(self):
        return self.pasta
class SpaghettiBuilder(PastaBuilder):
    def build(self):
        self.pasta.type = "Spaghetti"
        self.pasta.sauce = "Tomato"
        self.pasta.topping = "Parmesan"
        self.pasta.dressing = "Olive oil"
class PenneBuilder(PastaBuilder):
    def build(self):
        self.pasta.type = "Penne"
        self.pasta.sauce = "Cream"
        self.pasta.topping = "Chicken"
        self.pasta.dressing = "Basil"
class FusilliBuilder(PastaBuilder):
    def build(self):
        self.pasta.type = "Fusilli"
        self.pasta.sauce = "Pesto"
        self.pasta.topping = "Mozzarella"
        self.pasta.dressing = "Oregano"
spaghetti = SpaghettiBuilder()
spaghetti.build()
print(spaghetti.get_pasta())

penne = PenneBuilder()
penne.build()
print(penne.get_pasta())

fusilli = FusilliBuilder()
fusilli.build()
print(fusilli.get_pasta())
