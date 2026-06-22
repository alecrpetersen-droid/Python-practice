def greet(name: str) -> str:
    return f"Hello, {name}! Welcome to Python."


def main():
    names = ["Alice", "Bob", "Charlie"]

    for name in names:
        message = greet(name)
        print(message)



def get_languages():
    languages = {"p": "Python", "j": "JavaScript", "c": "C++"}
    print(f"{languages.get('j')} is a popular programming language.")

    for language in languages:
        print(f"{language} is a popular programming language.")
    print(f"There are {len(languages)}")
    languages["java"] = "Java"

if __name__ == "__main__":
    main()
    get_languages()
