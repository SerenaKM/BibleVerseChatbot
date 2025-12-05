import csv
import chardet

# Look up book to the numbers used in the dataset
book_mapping = {
    "Genesis": 1,
    "Exodus": 2,
    "Leviticus": 3,
    "Numbers": 4,
    "Deuteronomy": 5,
    "Joshua": 6,
    "Judges": 7,
    "Ruth": 8,
    "1 Samuel": 9,
    "2 Samuel": 10,
    "1 Kings": 11,
    "2 Kings": 12,
    "1 Chronicles": 13,
    "2 Chronicles": 14,
    "Ezra": 15,
    "Nehemiah": 16,
    "Esther": 17,
    "Job": 18,
    "Psalms": 19,
    "Proverbs": 20,
    "Ecclesiastes": 21,
    "Song of Solomon": 22,
    "Isaiah": 23,
    "Jeremiah": 24,
    "Lamentations": 25,
    "Ezekiel": 26,
    "Daniel": 27,
    "Hosea": 28,
    "Joel": 29,
    "Amos": 30,
    "Obadiah": 31,
    "Jonah": 32,
    "Micah": 33,
    "Nahum": 34,
    "Habakkuk": 35,
    "Zephaniah": 36,
    "Haggai": 37, 
    "Zechariah": 38,
    "Malachi": 39,
    "Matthew": 40,
    "Mark": 41,
    "Luke": 42,
    "John": 43,
    "Acts": 44,
    "Romans": 45,
    "1 Corinthians": 46,
    "2 Corinthians": 47,
    "Galatians": 48,
    "Ephesians": 49,
    "Philippians": 50,
    "Colossians": 51,
    "1 Thessalonians": 52,
    "2 Thessalonians": 53,
    "1 Timothy": 54,
    "2 Timothy": 55,
    "Titus": 56,
    "Philemon": 57,
    "Hebrews": 58,
    "James": 59,
    "1 Peter": 60,
    "2 Peter": 61,
    "1 John": 62,
    "2 John": 63,
    "3 John": 64,
    "Jude": 65,
    "Revelation": 66,
}

# Method to import csv files for each bible version
def importFile(fileName, fileListName):

    # Check encoding of file
    with open(fileName, "rb") as f: # open in binary mode
        rawdata = f.read(10000) # read a sample (10KB is usually enough)
    result = chardet.detect(rawdata)
    encoding = result["encoding"]

    # Reopen with detected encoding and append to list
    try:
        with open(fileName, mode="r", encoding=encoding) as file:
            fieldnames = ["id", "book_id", "chapter", "verse", "text"]
            csv_reader = csv.DictReader(file, fieldnames=fieldnames)
            next(csv_reader) # skip first line
            for row in csv_reader:
                fileListName.append(row)
    # Unless the encoding detected was incorrect
    except UnicodeDecodeError:
        with open(fileName, mode="r", encoding="latin-1") as file: # for legacy encoding
            fieldnames = ["id", "book_id", "chapter", "verse", "text"]
            csv_reader = csv.DictReader(file, fieldnames=fieldnames)
            next(csv_reader) # skip first line
            for row in csv_reader:
                fileListName.append(row)

def lookUpBook (book):
    for key, value in book_mapping.items():
        if book.lower().strip() == key.lower():
            return value
    return "Book not found!"