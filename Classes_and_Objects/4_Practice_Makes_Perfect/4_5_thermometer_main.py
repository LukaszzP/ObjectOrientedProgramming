import importlib
Thermometer = importlib.import_module("4_5_thermometer").Thermometer


def main():
    thermometer = Thermometer()
    thermometer.turn_on()
    thermometer.measure()
    thermometer.display()
    thermometer.turn_off()


if __name__ == "__main__":
    main()
