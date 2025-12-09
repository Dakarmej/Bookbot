def get_num_words(book_text):
    words = book_text.split()
    nwords = len(words)
    return nwords
    

def get_num_characters(book_text):
    count_per_character = {}
    for character in book_text:
        if character.isalpha():  # Check if it's a letter first
            character = character.lower()  # Convert to lowercase
            if character in count_per_character:
                count_per_character[character] += 1
            else:
                count_per_character[character] = 1
    return count_per_character

def reporting(count_per_character):
    print("--------- Character Count -------")
    sorted_characters = sorted(count_per_character.items(), key=lambda x: x[1], reverse=True)
    for character, count in sorted_characters:
        if character.isalpha():
            print(f"{character}: {count}")

