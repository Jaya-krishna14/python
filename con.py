class convert:
    def inches(self, i):
        self.i = i

    def to_convert(self):
        self.feet = self.i / 12

    def display(self):
        print("Inches:", self.i)
        print("Feet:", self.feet)


c = convert()
c.inches(24)   
c.to_convert()
c.display()