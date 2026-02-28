# PART 1: Dictionary with 5 African languages
# Created by Adeleye Emmanuella (Ella)

# Main dictionary containing 5 African languages and translations
african_languages = {
    "Yoruba": {
        "ọmọ": "child",
        "ilé": "house",
        "ọkàn": "heart",
        "omi": "water",
        "ọjọ́": "day",
        "báwo ni": "how are you",
        "adìẹ": "chicken",
        "ẹja": "fish",
        "iṣu": "yam",
        "àkàrà": "beans cake"
    },
    "Igbo": {
        "nwa": "child",
        "ụlọ": "house",
        "obi": "heart",
        "mmiri": "water",
        "ụbọchị": "day",
        "nọọ": "hello",
        "ọkụkọ": "chicken",
        "azụ": "fish",
        "ji": "yam",
        "agwa": "beans"
    },
    "Hausa": {
        "yaro": "child",
        "gida": "house",
        "zuciya": "heart",
        "ruwa": "water",
        "rana": "day",
        "sannu": "hello",
        "kaza": "chicken",
        "kifi": "fish",
        "doya": "yam",
        "wake": "beans"
    },
    "Swahili": {
        "mtoto": "child",
        "nyumba": "house",
        "moyo": "heart",
        "maji": "water",
        "siku": "day",
        "hujambo": "hello",
        "kuku": "chicken",
        "samaki": "fish",
        "viazi": "potatoes",
        "maharagwe": "beans"
    },
    "Zulu": {
        "ingane": "child",
        "indlu": "house",
        "inhliziyo": "heart",
        "amanzi": "water",
        "usuku": "day",
        "sawubona": "hello",
        "inkukhu": "chicken",
        "inhlanzi": "fish",
        "amazambane": "potatoes",
        "ubhontshisi": "beans"
    }
}

# Display the dictionary nicely
if __name__ == "__main__":
    print("=" * 60)
    print("🌍 AFRICAN LANGUAGES DICTIONARY")
    print("=" * 60)
    print(f"Created by: Adeleye Emmanuella")
    print("=" * 60)

    # Loop through each language and show its words
    for language, words in african_languages.items():
        print(f"\n📌 {language.upper()}")
        print("-" * 40)

        # Show each word and its translation
        for african_word, english_word in words.items():
            print(f"   {african_word:12} → {english_word}")

    print("\n" + "=" * 60)
    print(f"✅ Total languages: {len(african_languages)}")
    print(f"✅ Total words: {sum(len(words) for words in african_languages.values())}")
    print("=" * 60)