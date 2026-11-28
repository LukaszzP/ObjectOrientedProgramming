import importlib
TV = importlib.import_module("3_5_tv").TV


def main():
    tv = TV()
    tv.turn_on()
    tv.set_channels(["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery", "HBO"])

    for ch in [1, 4, 7, 10]:
        tv.set_channel(ch)
        tv.show_status()

    tv.turn_off()
    tv.show_status()


if __name__ == "__main__":
    main()
