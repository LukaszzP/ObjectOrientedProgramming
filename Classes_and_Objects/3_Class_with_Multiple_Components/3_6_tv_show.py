import importlib
TV = importlib.import_module("3_6_tv").TV


def main():
    tv = TV()
    tv.turn_on()
    tv.set_channels(["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery", "HBO"])
    tv.set_channel(4)
    tv.show_status()

    # Increase volume beyond 10 to test upper bound
    for _ in range(12):
        tv.increase_volume()
    tv.show_status()

    # Decrease volume
    tv.decrease_volume()
    tv.decrease_volume()
    tv.show_status()

    # Decrease volume beyond 0 to test lower bound
    for _ in range(10):
        tv.decrease_volume()
    tv.show_status()

    tv.turn_off()
    tv.show_status()


if __name__ == "__main__":
    main()
