import importlib
tv_module = importlib.import_module("3_1_tv")
TV = tv_module.TV


def main():
    tv = TV()
    tv.show_status()
    tv.turn_on()
    tv.show_status()
    tv.turn_off()
    tv.show_status()


if __name__ == "__main__":
    main()
