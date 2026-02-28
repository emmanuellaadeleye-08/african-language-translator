# PART 2: Translator (Command Line Version)
# Created by Adeleye Emmanuella (Ella)

# Dictionary from Part 1
translations = {
    "Yoruba": {
        "ọmọ": "child",
        "ilé": "house",
        "ọkàn": "heart",
        "omi": "water",
        "ọjọ́": "day",
        "báwo ni": "how are you",
        "adìẹ": "chicken"
    },
    "Igbo": {
        "nwa": "child",
        "ụlọ": "house",
        "obi": "heart",
        "mmiri": "water",
        "ụbọchị": "day",
        "nọọ": "hello",
        "ọkụkọ": "chicken"
    },
    "Hausa": {
        "yaro": "child",
        "gida": "house",
        "zuciya": "heart",
        "ruwa": "water",
        "rana": "day",
        "sannu": "hello",
        "kaza": "chicken"
    },
    "Swahili": {
        "mtoto": "child",
        "nyumba": "house",
        "moyo": "heart",
        "maji": "water",
        "siku": "day",
        "hujambo": "hello",
        "kuku": "chicken"
    },
    "Zulu": {
        "ingane": "child",
        "indlu": "house",
        "inhliziyo": "heart",
        "amanzi": "water",
        "usuku": "day",
        "sawubona": "hello",
        "inkukhu": "chicken"
    }
}


def translate():
    print("=" * 50)
    print("🌍 AFRICAN LANGUAGE TRANSLATOR")
    print("=" * 50)
    print("Created by: Adeleye Emmanuella")
    print("=" * 50)

    # Show available languages
    print("\n📌 Available languages:")
    for i, lang in enumerate(translations.keys(), 1):
        print(f"   {i}. {lang}")

    # Get language from user
    while True:
        try:
            choice = int(input("\n👉 Select language (1-5): "))
            if 1 <= choice <= 5:
                selected_lang = list(translations.keys())[choice - 1]
                break
            else:
                print("⚠️ Please enter a number between 1 and 5")
        except ValueError:
            print("⚠️ Please enter a valid number")

    # Get word from user
    word = input(f"🔤 Enter a word in {selected_lang}: ").strip().lower()

    # Translate
    translation = translations[selected_lang].get(word)

    # Show result
    print("\n" + "=" * 50)
    if translation:
        print(f"✅ '{word}' in English means: **{translation}**")
    else:
        print(f"❌ Sorry, '{word}' not found in {selected_lang} dictionary")
        print("\n💡 Try these words:")
        example_words = list(translations[selected_lang].keys())[:3]
        for ex in example_words:
            print(f"   • {ex}")
    print("=" * 50)


# Run the translator
if __name__ == "__main__":
    translate()

    # Ask if user wants to translate again
    while True:
        again = input("\n🔄 Translate another word? (yes/no): ").lower()
        if again == "yes":
            print("\n" * 2)
            translate()
        elif again == "no":
            print("\n👋🏾 Thanks for using the translator! Goodbye, Ella!")
            break
        else:
            print("Please type 'yes' or 'no'")