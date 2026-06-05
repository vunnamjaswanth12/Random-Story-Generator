import random
import os
import sys

# Color codes for terminal beauty
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    END = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

# Initialize lists of words
names = ["Barnaby", "Sir Fluffington", "Zog the Invader", "Captain Beatrice", "Professor Pumpernickel", "Luna", "Bob"]
places = ["the Whispering Woods", "a floating sushi bar", "the dark side of the moon", "a cardboard box", "the underwater city of Atlantis", "a suspicious looking taco stand"]
actions = ["accidentally summoned a giant rubber duck", "danced the tango with a confused raccoon", "teleported into a pool of chocolate pudding", "tried to explain quantum physics to a squirrel", "discovered that gravity was just a suggestion"]
objects = ["a glowing laser pointer", "a half-eaten sandwich", "a crown made of cheese", "a map pointing to nowhere", "a legendary squeaky hammer"]
resolutions = ["and they lived bizarrely ever after.", "and nothing was ever the same again.", "but then they woke up and realized it was all a dream.", "and everyone lived happily, except for the giant rubber duck."]

# Multi-genre templates
TEMPLATES = {
    "Funny": [
        "One fine day, {name} traveled to {place}. While there, {name} {action} using {object}, {resolution}"
    ],
    "Adventure": [
        "In the heart of {place}, the brave explorer {name} searched for {object}. Suddenly, {name} {action}, {resolution}"
    ],
    "Sci-Fi": [
        "Log entry, stardate 4022. {name} materialized in {place}. Without warning, {name} {action} with {object}, {resolution}"
    ],
    "Mystery": [
        "The detective, {name}, arrived at {place} under the cover of night. Clutched in their hand was {object}. It was then that {name} {action}, {resolution}"
    ]
}

def print_header(title):
    print(f"\n{Colors.HEADER}{Colors.BOLD}{'=' * 60}")
    print(f" {title.center(58)} ")
    print(f"{'=' * 60}{Colors.END}\n")

def get_random_story(genre=None):
    if not genre or genre not in TEMPLATES:
        genre = random.choice(list(TEMPLATES.keys()))
    
    template = random.choice(TEMPLATES[genre])
    
    # Select random elements
    selected_name = random.choice(names)
    selected_place = random.choice(places)
    selected_action = random.choice(actions)
    selected_object = random.choice(objects)
    selected_resolution = random.choice(resolutions)
    
    # Format the story
    story = template.format(
        name=selected_name,
        place=selected_place,
        action=selected_action,
        object=selected_object,
        resolution=selected_resolution
    )
    return story, genre

def play_mad_libs():
    print_header("Mad Libs - Custom Story Creator")
    print("Fill in the blanks to create your own unique story!\n")
    
    custom_name = input(f"{Colors.BLUE}Enter a name (e.g., Detective Pikachu): {Colors.END}").strip() or "Bob"
    custom_place = input(f"{Colors.BLUE}Enter a place (e.g., a haunted library): {Colors.END}").strip() or "the corner store"
    custom_action = input(f"{Colors.BLUE}Enter an action (e.g., tried to eat a phone): {Colors.END}").strip() or "tripped over a cloud"
    custom_object = input(f"{Colors.BLUE}Enter an object (e.g., a magic wand): {Colors.END}").strip() or "a soggy boot"
    custom_resolution = input(f"{Colors.BLUE}Enter a funny resolution/ending: {Colors.END}").strip() or "and was never seen again."
    
    genre = random.choice(list(TEMPLATES.keys()))
    template = random.choice(TEMPLATES[genre])
    
    story = template.format(
        name=custom_name,
        place=custom_place,
        action=custom_action,
        object=custom_object,
        resolution=custom_resolution
    )
    
    print_header("Your Custom Story")
    print(f"{Colors.GREEN}{Colors.BOLD}{story}{Colors.END}\n")
    
    save_option = input("Would you like to save this story to 'saved_stories.txt'? (y/n): ").strip().lower()
    if save_option == 'y':
        save_story(story, genre)

def manage_words():
    global names, places, actions, objects
    while True:
        print_header("Word Bank Manager")
        print("1. View current word lists")
        print("2. Add a new Name")
        print("3. Add a new Place")
        print("4. Add a new Action")
        print("5. Return to Main Menu")
        
        choice = input(f"\n{Colors.CYAN}Select an option (1-5): {Colors.END}").strip()
        
        if choice == '1':
            print(f"\n{Colors.BOLD}--- Names ---{Colors.END}\n" + ", ".join(names))
            print(f"\n{Colors.BOLD}--- Places ---{Colors.END}\n" + ", ".join(places))
            print(f"\n{Colors.BOLD}--- Actions ---{Colors.END}\n" + ", ".join(actions))
            print(f"\n{Colors.BOLD}--- Objects ---{Colors.END}\n" + ", ".join(objects))
            input(f"\n{Colors.WARNING}Press Enter to continue...{Colors.END}")
        elif choice == '2':
            new_name = input("Enter new name: ").strip()
            if new_name:
                names.append(new_name)
                print(f"Added '{new_name}' to Names!")
        elif choice == '3':
            new_place = input("Enter new place: ").strip()
            if new_place:
                places.append(new_place)
                print(f"Added '{new_place}' to Places!")
        elif choice == '4':
            new_action = input("Enter new action: ").strip()
            if new_action:
                actions.append(new_action)
                print(f"Added '{new_action}' to Actions!")
        elif choice == '5':
            break
        else:
            print(f"{Colors.FAIL}Invalid option. Please try again.{Colors.END}")

def save_story(story, genre):
    try:
        with open("saved_stories.txt", "a", encoding="utf-8") as f:
            f.write(f"Genre: {genre}\n")
            f.write(f"Story: {story}\n")
            f.write("-" * 40 + "\n")
        print(f"{Colors.GREEN}Story saved successfully to 'saved_stories.txt'!{Colors.END}")
    except Exception as e:
        print(f"{Colors.FAIL}Error saving story: {e}{Colors.END}")

def main():
    # Setup for windows console color compatibility
    if os.name == 'nt':
        os.system('color')
        
    while True:
        print_header("Random Story Generator")
        print("1. Generate a Completely Random Story")
        print("2. Choose Genre and Generate Story")
        print("3. Play Mad Libs (Customized Input)")
        print("4. Manage Word Bank")
        print("5. Exit")
        
        choice = input(f"\n{Colors.CYAN}Select an option (1-5): {Colors.END}").strip()
        
        if choice == '1':
            story, genre = get_random_story()
            print_header(f"Random Story [{genre}]")
            print(f"{Colors.GREEN}{Colors.BOLD}{story}{Colors.END}\n")
            save_option = input("Would you like to save this story? (y/n): ").strip().lower()
            if save_option == 'y':
                save_story(story, genre)
                
        elif choice == '2':
            print("\nSelect a Genre:")
            genres = list(TEMPLATES.keys())
            for idx, g in enumerate(genres, 1):
                print(f"{idx}. {g}")
            
            genre_choice = input(f"\nChoose a genre (1-{len(genres)}): ").strip()
            try:
                genre_idx = int(genre_choice) - 1
                if 0 <= genre_idx < len(genres):
                    selected_genre = genres[genre_idx]
                    story, genre = get_random_story(selected_genre)
                    print_header(f"{genre} Story")
                    print(f"{Colors.GREEN}{Colors.BOLD}{story}{Colors.END}\n")
                    save_option = input("Would you like to save this story? (y/n): ").strip().lower()
                    if save_option == 'y':
                        save_story(story, genre)
                else:
                    print(f"{Colors.FAIL}Invalid genre selection.{Colors.END}")
            except ValueError:
                print(f"{Colors.FAIL}Please enter a valid number.{Colors.END}")
                
        elif choice == '3':
            play_mad_libs()
            
        elif choice == '4':
            manage_words()
            
        elif choice == '5':
            print(f"\n{Colors.BLUE}Thank you for playing! Keep creating stories!{Colors.END}\n")
            sys.exit(0)
            
        else:
            print(f"{Colors.FAIL}Invalid choice. Please choose between 1 and 5.{Colors.END}")

if __name__ == "__main__":
    main()