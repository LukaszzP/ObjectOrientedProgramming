class Phone:
    def __init__(self, brand, model, battery_level=100):
        self.brand = brand
        self.model = model
        self.battery_level = battery_level
        self.is_locked = True
        self.current_app = None

    def unlock(self):
        self.is_locked = False
        print(f"{self.brand} {self.model} is now unlocked.")

    def open_app(self, app_name):
        if self.is_locked:
            print("Cannot open app. Phone is locked.")
        elif self.battery_level <= 0:
            print("Battery dead. Please charge the phone.")
        else:
            self.current_app = app_name
            self.battery_level = max(0, self.battery_level - 5)
            print(f"Opened {app_name}. Battery level: {self.battery_level}%")

    def charge(self, amount):
        self.battery_level = min(100, self.battery_level + amount)
        print(f"Charged phone. Current battery level: {self.battery_level}%")

    def display_properties(self):
        status = "Locked" if self.is_locked else "Unlocked"
        print(f"Phone: {self.brand} {self.model} | Battery: {self.battery_level}% | Status: {status} | Active App: {self.current_app}")


def main():
    my_phone = Phone("Samsung", "Galaxy S24", 80)
    my_phone.display_properties()
    my_phone.unlock()
    my_phone.open_app("Spotify")
    my_phone.charge(15)
    my_phone.display_properties()


if __name__ == "__main__":
    main()
