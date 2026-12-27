class Questions():
    def __init__(self):
        self.everyday_questions = [
            "EXAMS",
            "PUT IT TOGETHER",
            "KEEP GOING",
            "NEVER GIVE UP",
            "GIVE ME A SHOUT"            
        ]
        
        self.tech_and_inventions_questions = [
            "SMARTPHONES",
            "COMPUTERS",
            "ROBOTICS",
            "AI",
            "INNOVATIONS"
        ]
        
        self.entertainment_questions = [
            "MOVIES",
            "MUSIC",
            "TV SHOWS",
            "CELEBRITIES",
            "THEATER"
        ]
        
        self.history_buff_questions = [
            "ANCIENT CIVILIZATIONS",
            "WORLD WARS",
            "FAMOUS LEADERS",
            "HISTORICAL EVENTS",
            "CULTURAL HISTORY"
        ]
        
        self.sports_and_games_questions = [
            "FOOTBALL",
            "BASKETBALL",
            "TENNIS",
            "CRICKET",
            "OLYMPICS"
        ]
        
        self.geography_questions = [
            "COUNTRIES",
            "CITIES",
            "LANDMARKS",
            "MAPS",
            "NATURAL FEATURES"
        ]
        
        self.transportation_questions = [
            "CARS",
            "TRAINS",
            "PLANES",
            "SHIPS",
            "PUBLIC TRANSPORT"
        ]
        
        self.around_the_house_questions = [
            "KITCHEN",
            "LIVING ROOM",
            "BEDROOM",
            "BATHROOM",
            "GARDEN"
        ]
        
        self.food_and_drink_questions = [
            "FRUITS",
            "VEGETABLES",
            "MEALS",
            "SNACKS",
            "BEVERAGES"
        ]
        
        self.plants_and_animals_questions = [
            "PLANTS",
            "ANIMALS",
            "INSECTS",
            "BIRDS",
            "MARINE LIFE"
        ]
        
        self.family_questions = [
            "PARENTS",
            "SIBLINGS",
            "CHILDREN",
            "RELATIVES",
            "FAMILY EVENTS"
        ]
        
        self.fun_and_games_questions = [
            "TRIVIA",
            "PUZZLES",
            "BOARD GAMES",
            "VIDEO GAMES",
            "OUTDOOR GAMES"
        ]
        
        self.question_types = {
            "everyday": self.everyday_questions,
            "tech and inventions": self.tech_and_inventions_questions,
            "entertainment": self.entertainment_questions,
            "history buff": self.history_buff_questions,
            "sports and games": self.sports_and_games_questions,
            "geography": self.geography_questions,
            "transportation": self.transportation_questions,
            "around the house": self.around_the_house_questions,
            "food and drink": self.food_and_drink_questions,
            "plants and animals": self.plants_and_animals_questions,
            "family": self.family_questions,
            "fun and games": self.fun_and_games_questions
        }

def main():
    question_type_known = False
    q = Questions()
    while not question_type_known:
        question_type = input("Enter question type: ").lower().strip()
        for question_category in q.question_types:
            print(question_category.title())
        if question_type in q.question_types:
            question_type_known = True
            for question in q.question_types[question_type]:
                print(question)
        else:
            print("Invalid question type.")


if __name__ == "__main__":
    main()
