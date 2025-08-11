# Script to count occurrences of 'in' (case-insensitive) in a text file

def count_in(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        text = f.read().lower()
    return text.count('in')

if __name__ == '__main__':
    filename = input('Enter the path to the text file: ')
    count = count_in(filename)
    print(f"The string 'in' appears {count} times in the file.")
