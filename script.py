import re # for natural language parsing with regex
from preprocess import importFile, lookUpBook

# To end the conversation with the chatbot
exit_commands = ("quit", "goodbye", "exit", "no", "stop")

# Create separate lists for each Bible version
asv_bible = []
importFile("t_asv.csv", asv_bible)

bbe_bible = []
importFile("t_bbe.csv", bbe_bible)

dby_bible = []
importFile("t_dby.csv", dby_bible)

kjv_bible = []
importFile("t_kjv.csv", kjv_bible)

wbt_bible = []
importFile("t_wbt.csv", wbt_bible)

web_bible = []
importFile("t_web.csv", web_bible)

ylt_bible = []
importFile("t_ylt.csv", ylt_bible)

class BibleChatbot:

    # Chat with user until the user indicates they do not want to continue the conversation
    def chat(self):
        user_message = input("Hi, I'm a Bible verse Chatbot. How can I help you today? ")

        while not self.exit_convo(user_message):
            user_message = self.respond(user_message)

    # Exit conversation with user
    def exit_convo(self, user_message):
        for exit_command in exit_commands:
            if exit_command.lower() in user_message.lower():
                print("Ok, have a nice day! ")
                return True
        return False

    # Find intent (Bible verse)
    def find_verse(self, user_message):
        # Regex to capture expected format of "Book Chapter: Verse"
        match = re.match(r"(\d?(\w+\s+)*)(\d+):(\d+)", user_message.strip())
        if match:
            book = match.group(1) # ignore group 2 as this is only the inner title and will not pick up multiple word book names
            chapter = match.group(3)
            verse = match.group(4)
            return book, chapter, verse
        return print("Invalid bible verse! ")
    
    # Extract candidate entities from user message and map to numeric code
    def map_code(self, user_message):
        book, chapter, verse = self.find_verse(user_message)
        book_number = lookUpBook(book)
        return book_number, chapter, verse
    
    # Compare versions
    def compare_versions(self, bible_version, book_number, chapter, verse):
        for entry in bible_version:
            if entry["book_id"] == str(book_number) and entry["chapter"] == str(chapter) and entry["verse"] == str(verse):
                return entry["text"]
    
    # Respond to user by querying CSVs
    def respond(self, user_message):
        book_number, chapter, verse = self.map_code(user_message)

        # Look up in the different bible versions
        print("American Standard: ", end="")
        print(self.compare_versions(asv_bible, book_number, chapter, verse))

        print("Bible in Basic English: ", end="")
        print(self.compare_versions(bbe_bible, book_number, chapter, verse))

        print("Darby English Bible: ", end="")
        print(self.compare_versions(dby_bible, book_number, chapter, verse))

        print("King James Version: ", end="")
        print(self.compare_versions(kjv_bible, book_number, chapter, verse))

        print("World English Bible: ", end="")
        print(self.compare_versions(wbt_bible, book_number, chapter, verse))

        print("Webster's Bible: ", end="")
        print(self.compare_versions(web_bible, book_number, chapter, verse))

        print("ioung's Literal Translation: ", end="")
        print(self.compare_versions(ylt_bible, book_number, chapter, verse))

        input_message = input("Do you have any other questions? ")
        return input_message

chatbot = BibleChatbot()
chatbot.chat()