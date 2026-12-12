import os

ENTRY = "★★★★☆ Chef eats rotisserie chicken over the sink, calls my stare 'begging,' hides my pill in cheese like I can't count — then saves me the skin. Would renew forever."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
