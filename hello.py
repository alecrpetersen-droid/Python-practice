def greet(name: str) -> str:
    return f"Hello, {name}! Welcome to Python."

def main():
    names = ["Alice", "Bob", "Charlie"]
    for name in names:
        print(greet(name))

if __name__ == "__main__":    main()