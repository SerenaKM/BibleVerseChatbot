import re # for natural language parsing with regex
from project.preprocess import importFile, lookUpBook

# To end the conversation with the chatbot
exit_commands = ("quit", "goodbye", "exit", "no", "stop")

# Create separate lists for each Bible version
asv_bible = []
importFile("data/t_asv.csv", asv_bible)

bbe_bible = []
importFile("data/t_bbe.csv", bbe_bible)

dby_bible = []
importFile("data/t_dby.csv", dby_bible)

kjv_bible = []
importFile("data/t_kjv.csv", kjv_bible)

wbt_bible = []
importFile("data/t_wbt.csv", wbt_bible)

web_bible = []
importFile("data/t_web.csv", web_bible)

ylt_bible = []
importFile("data/t_ylt.csv", ylt_bible)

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
        user_message = re.sub(r"\s+", " ", user_message, flags=re.UNICODE).strip()
        match = re.match(r"^\s*(\d?\s*[A-Za-z]+(?:\s+[A-Za-z]+)*)\s+(\d+):(\d+)\s*$", user_message)
        if match:
            book = match.group(1) 
            chapter = match.group(2)
            verse = match.group(3)
            return book, chapter, verse
        return None
    
    # Extract candidate entities from user message and map to numeric code
    def map_code(self, user_message):
        result = self.find_verse(user_message)

        if result is None: 
            raise ValueError("Invalid bible verse format")
        
        book, chapter, verse = result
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
        asv = self.compare_versions(asv_bible, book_number, chapter, verse)
        print(asv)

        print("Bible in Basic English: ", end="")
        bbe = self.compare_versions(bbe_bible, book_number, chapter, verse)
        print(bbe)
    
        print("Darby English Bible: ", end="")
        dby = self.compare_versions(dby_bible, book_number, chapter, verse)
        print(dby)

        print("King James Version: ", end="")
        kjv = self.compare_versions(kjv_bible, book_number, chapter, verse)
        print(kjv)

        print("World English Bible: ", end="")
        wbt = self.compare_versions(wbt_bible, book_number, chapter, verse)
        print(wbt)

        print("Webster's Bible: ", end="")
        web = self.compare_versions(web_bible, book_number, chapter, verse)
        print(web)

        print("Young's Literal Translation: ", end="")
        ylt = self.compare_versions(ylt_bible, book_number, chapter, verse)
        print(ylt)

        input_message = input("Do you have any other questions? ")
        return input_message
    
    # Second interface for Flask, returns a dictionary rather than print to terminal
    def get_response(self, user_message):
        book_number, chapter, verse = self.map_code(user_message)

        return {
            "American Standard": self.compare_versions(asv_bible, book_number, chapter, verse),
            "Bible in Basic English": self.compare_versions(bbe_bible, book_number, chapter, verse),
            "Darby English Bible": self.compare_versions(dby_bible, book_number, chapter, verse),
            "King James Version": self.compare_versions(kjv_bible, book_number, chapter, verse),
            "World English Bible": self.compare_versions(wbt_bible, book_number, chapter, verse),
            "Webster's Bible": self.compare_versions(web_bible, book_number, chapter, verse),
            "Young's Literal Translation": self.compare_versions(ylt_bible, book_number, chapter, verse)
        }

if __name__ == "__main__":
    chatbot = BibleChatbot()
    chatbot.chat()