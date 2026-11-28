import importlib
TV = importlib.import_module("3_3_tv").TV


def main():
    tv = TV()
    tv.show_status()
    tv.turn_on()
    tv.show_status()
    tv.set_channel(5)
    tv.show_status()
    tv.turn_off()
    tv.show_status()


if __name__ == "__main__":
    main()
