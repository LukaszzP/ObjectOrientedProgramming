class Statistics:
    def __init__(self):
        self.numbers = []

    def add_number_from_keyboard(self):
        num = float(input("Enter a number: "))
        self.numbers.append(num)

    def add_number(self, num):
        self.numbers.append(num)

    def display_numbers(self):
        print("Numbers:", " ".join(str(n) for n in self.numbers))

    def get_max(self):
        return max(self.numbers) if self.numbers else None

    def get_min(self):
        return min(self.numbers) if self.numbers else None

    def get_mean(self):
        return sum(self.numbers) / len(self.numbers) if self.numbers else None

    def get_median(self):
        if not self.numbers:
            return None
        sorted_nums = sorted(self.numbers)
        n = len(sorted_nums)
        mid = n // 2
        if n % 2 == 1:
            return sorted_nums[mid]
        else:
            return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2

    def print_statistics(self):
        print(f"Minimum:         {self.get_min()}")
        print(f"Maximum:         {self.get_max()}")
        print(f"Arithmetic mean: {self.get_mean()}")
        print(f"Median:          {self.get_median()}")


def main():
    stats = Statistics()
    for n in [12, 37, 6, 9, 17]:
        stats.add_number(n)

    stats.display_numbers()
    stats.print_statistics()


if __name__ == "__main__":
    main()
