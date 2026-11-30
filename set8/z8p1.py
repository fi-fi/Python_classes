
from points import Point


class Rectangle:

    def __init__(self, x1, y1, x2, y2):
        # Wymagamy x1 < x2 oraz y1 < y2.
        if x1 >= x2 or y1 >= y2:
            raise ValueError("Improper coordinates!")

        self.pt1 = Point(x1, y1)
        self.pt2 = Point(x2, y2)

    def __str__(self):
        return f"[{self.pt1}, {self.pt2}]"

    def __repr__(self):
        return (
            f"Rectangle({self.pt1.x}, {self.pt1.y}, "
            f"{self.pt2.x}, {self.pt2.y})"
        )

    def __eq__(self, other):
        if not isinstance(other, Rectangle):
            return NotImplemented

        return self.pt1 == other.pt1 and self.pt2 == other.pt2

    def __ne__(self, other):
        return not self == other

    @property
    def top(self):
        return self.pt2.y
    
    @property
    def bottom(self):
            return self.pt1.y
        
    @property
    def left(self):
            return self.pt1.x
        
    @property
    def right(self):
            return self.pt2.x
        
    @property
    def topleft(self):
        return Point(self.left, self.top)

    @property
    def bottomleft(self):
        return Point(self.left, self.bottom)

    @property
    def topright(self):
        return Point(self.right, self.top)

    @property
    def bottomright(self):
        return Point(self.right, self.bottom)
    
    @property
    def width(self):
        return self.right - self.left

    @property
    def height(self):
        return self.top - self.bottom
    
    @property
    def center(self):

        x = (self.pt1.x + self.pt2.x) / 2
        y = (self.pt1.y + self.pt2.y) / 2
        return Point(x, y)

    def area(self):
        
        width = self.pt2.x - self.pt1.x
        height = self.pt2.y - self.pt1.y
        return width * height

    def move(self, x, y):
        
        self.pt1.x += x
        self.pt1.y += y

        self.pt2.x += x
        self.pt2.y += y

    def intersection(self, other):
    

        x1 = max(self.pt1.x, other.pt1.x)
        y1 = max(self.pt1.y, other.pt1.y)

        x2 = min(self.pt2.x, other.pt2.x)
        y2 = min(self.pt2.y, other.pt2.y)

        if x1 >= x2 or y1 >= y2:
            return None

        return Rectangle(x1, y1, x2, y2)

    def cover(self, other):

        x1 = min(self.pt1.x, other.pt1.x)
        y1 = min(self.pt1.y, other.pt1.y)

        x2 = max(self.pt2.x, other.pt2.x)
        y2 = max(self.pt2.y, other.pt2.y)

        return Rectangle(x1, y1, x2, y2)

    def make4(self):

        cx = (self.pt1.x + self.pt2.x) / 2
        cy = (self.pt1.y + self.pt2.y) / 2

        x1 = self.pt1.x
        y1 = self.pt1.y
        x2 = self.pt2.x
        y2 = self.pt2.y

        return (
            Rectangle(x1, cy, cx, y2),
            Rectangle(cx, cy, x2, y2),
            Rectangle(x1, y1, cx, cy),
            Rectangle(cx, y1, x2, cy)
        )
    
    @classmethod
    def from_points(cls, points):
        p1, p2 = points
        return cls(p1.x, p1.y, p2.x, p2.y)