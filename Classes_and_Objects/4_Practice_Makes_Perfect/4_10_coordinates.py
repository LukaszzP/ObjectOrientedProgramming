class C:
    def __init__(self, points):
        self.points = points

    def m(self, n):
        first_quadrant_count = sum(1 for x, y in self.points if x > 0 and y > 0)
        return first_quadrant_count >= n


def main():
    obj = C([[2, 3], [1, 8], [-6, 4], [3, -7]])
    print(obj.m(2))
    print(obj.m(3))


if __name__ == "__main__":
    main()
