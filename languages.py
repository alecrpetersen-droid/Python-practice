languages = ["C#", "Typescript", "Dart"]

def display_languages(languages):
    print("Here are some programming languages:")
    for language in languages:
        print(f"- {language}")
    print(f"Total languages: {len(languages)}")

    languages.append("Python")
    print("\nAfter adding Python:")
    for language in languages:
        print(f"- {language}")

    print(f"\nTotal languages after adding Python: {len(languages)}")

if __name__ == "__main__":
    display_languages(languages)