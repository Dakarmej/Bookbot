import sys
from stats import get_num_characters, reporting, get_num_words

def get_book_text(path):
    with open(path) as file:
        book_text = file.read()
    return book_text

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    filepath = sys.argv[1]  # Get the book path from command line argument
    
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    
    book_text = get_book_text(filepath)
    nwords = get_num_words(book_text)
    count_per_character = get_num_characters(book_text)
    
    print("----------- Word Count ----------")
    print(f"Found {nwords} total words")
    
    reporting(count_per_character)

main()