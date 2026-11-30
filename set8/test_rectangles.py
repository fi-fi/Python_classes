
import pytest

from z8p1 import Rectangle
from points import Point

class TestRectangle:
    
    def setup_method(self,test_method):
        self.r1 = Rectangle(0, 0, 4, 4)
        self.r2 = Rectangle(2, 2, 6, 6)
    
    def teardown_method(self,test_method):
        pass

    def test_init(self):
        # r = Rectangle(1, 2, 5, 6)
        assert self.r1.pt1 == Point(0, 0)
        assert self.r1.pt2 == Point(4, 4)
        with pytest.raises(ValueError):
            Rectangle(4, 0, 2, 5)
        with pytest.raises(ValueError):
            Rectangle(0, 5, 4, 2)

    def test_str(self):
        assert str(self.r1) == "[(0, 0), (4, 4)]"

    def test_repr(self):
        assert repr(self.r1) == "Rectangle(0, 0, 4, 4)"

    def test_eq(self):
        r = Rectangle(0, 0, 4, 4)
        assert self.r1 == r

    def test_ne(self):
        r = Rectangle(1, 1, 4, 4)
        assert self.r1 != r

    def test_top(self):
        assert self.r1.top == 4
    
    def test_bottom(self):
        assert self.r1.bottom == 0
        
    def test_left(self):
        assert self.r1.left == 0
        
    def test_right(self):
        assert self.r1.right == 4
        
    def test_topleft(self):
        assert self.r1.topleft == Point(0,4)

    def test_bottomleft(self):
        assert self.r1.bottomleft == Point(0,0)

    def test_topright(self):
        assert self.r1.topright== Point(4,4)

    def test_bottomright(self):
        assert self.r1.bottomright == Point(4,0)
    
    def test_width(self):
        assert self.r1.width == 4

    def test_height(self):
        assert self.r1.height == 4
    
    def test_center(self):
        assert self.r1.center == Point(2, 2)

    def test_area(self):
        assert self.r1.area() == 16

    def test_move(self):
        self.r1.move(2, 3)

        assert self.r1.pt1 == Point(2, 3)
        assert self.r1.pt2 == Point(6, 7)

    def test_intersection(self):
        result = self.r1.intersection(self.r2)

        assert result == Rectangle(2, 2, 4, 4)

    def test_no_intersection(self):
        r = Rectangle(5, 5, 7, 7)

        assert self.r1.intersection(r) is None

    def test_cover(self):
        result = self.r1.cover(self.r2)

        assert result == Rectangle(0, 0, 6, 6)

    def test_make4(self):
        result = self.r1.make4()

        assert len(result) == 4

        expected = (
            Rectangle(0, 2, 2, 4),
            Rectangle(2, 2, 4, 4),
            Rectangle(0, 0, 2, 2),
            Rectangle(2, 0, 4, 2)
        )

        assert result == expected
    
    def test_from_points(self):
        p1 = Point(0, 0)
        p2 = Point(4, 4)

        r1 = Rectangle.from_points((p1, p2))
        r2 = Rectangle.from_points([p1, p2])

        assert r1 == Rectangle(0, 0, 4, 4)
        assert r2 == Rectangle(0, 0, 4, 4)

if __name__ == "__main__":
    pytest.main()
