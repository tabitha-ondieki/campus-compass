# Campus Compass
# A text-based directory of Angelo State University resources.
# Features: emergency help, browse, search by category or keyword, favorites,
# adding your own resources, and saving favorites and resources to files.
# Author: Tabitha Ondieki    Course: CS 1314

import re

from resources import resources

SAFETY_CATEGORY = "Safety & Emergency Services"

# List of categories for the resources
CATEGORIES = [
    "Academic & Study Resources",
    "Food & Dining",
    "Health & Wellness",
    "Career & Financial Support",
    "Technology & Student Help",
    "Recreation & Campus Life",
    "Safety & Emergency Services",
]

# List of favorite resources
FAVORITES = []

FAVORITES_FILE = "favorites.txt"

CUSTOM_FILE = "custom_resources.txt"

# Phone pattern: 3 digits, dash, 3 digits, dash, 4 digits (like 325-942-2371)
PHONE_PATTERN = r"\d{3}-\d{3}-\d{4}"

# Show the menu
def show_menu():
    print("\n===== Campus Compass =====")
    print("1. Emergency contacts and help")
    print("2. Browse all campus resources")
    print("3. Find resources by category")
    print("4. Search resources by keyword")
    print("5. View my favorite resources")
    print("6. Add my own resource")
    print("7. Exit Campus Compass")

# Show the resource
def show_resource(resource, number=None):
    """Print one resource. If a number is given, show it before the name."""
    if number is not None:
        print(f"\n{number}. {resource['name']}")
    else:
        print(f"\n{resource['name']}")
    print(f"   Category: {resource['category']}")
    print(f"   Location: {resource['location']}")
    print(f"   Hours: {resource['hours']}")
    print(f"   Contact: {resource['contact']}")
    print(f"   Notes: {resource['notes']}")

# Browse all resources
def browse_all_resources():
    """Show every resource, numbered."""
    print("\n=== All Campus Resources ===")
    if not resources:
        print("No resources are available right now.")
        return
    for number, resource in enumerate(resources, start=1):
        show_resource(resource, number)
    offer_to_save(resources)

# Show the emergency help
def show_emergency_help():
    """Show urgent contacts first, then campus safety resources."""
    print("\n=== EMERGENCY HELP ===")
    print("Life-threatening emergency: call 911")
    print("Suicide & Crisis Lifeline: call or text 988")
    print("\n--- Angelo State safety resources ---")
    found = False
    for resource in resources:
        if resource["category"] == SAFETY_CATEGORY:
            show_resource(resource)
            found = True
    if not found:
        print("No campus safety resources found. In an emergency, call 911.")

# Ask for a valid number
def get_number(prompt, low, high):
    """Keep asking until the user enters a whole number from low to high.
    Returns the number, or None if the user just presses Enter."""
    while True:
        text = input(prompt).strip()
        if text == "":
            return None
        try:
            number = int(text)
        except ValueError:
            print("Please enter a number, not letters or symbols.")
            continue
        if number < low or number > high:
            print(f"Please enter a number between {low} and {high}.")
            continue
        return number

# Find resources by category
def find_resources_by_category():
    """ Let the user pick a category and show its resources."""
    print("\n=== Find Resources by Category ===")
    for number, category in enumerate(CATEGORIES, start=1):
        print(f"{number}. {category}")

    choice = get_number("Choose a category: ", 1, len(CATEGORIES))
    if choice is None:
        return

    selected = CATEGORIES[choice - 1]
    print(f"\n=== Resources in the {selected} category ===")

    matches = []
    for resource in resources:
        if resource["category"] == selected:
            matches.append(resource)

    if not matches:
        print("No resources found in that category.")
        return

    for number, resource in enumerate(matches, start=1):
        show_resource(resource, number)
    offer_to_save(matches)

# Search resources by keyword
def search_resources_by_keyword():
    """ Search names, categories, tags, and notes for one or more words."""
    print("\n=== Search Resources by Keyword ===")
    keyword = input("Enter a word to search for: ").strip().lower()

    if keyword == "":
        print("Please enter a word to search for.")
        return

    # Split the search into separate words
    words = keyword.split()

    matches = []
    for resource in resources:
        tags_text = " ".join(resource["tags"])
        search_text = (
            resource["name"] + " "
            + resource["category"] + " "
            + tags_text + " "
            + resource["notes"]
        ).lower()
        # Only a match if every word is in the search text
        matched = True
        for word in words:
            if word not in search_text:
                matched = False
        if matched:
            matches.append(resource)

    if not matches:
        print(f"No resources found containing the word '{keyword}'.")
        return

    for number, resource in enumerate(matches, start=1):
        show_resource(resource, number)
    offer_to_save(matches)

# Save favorites to a file
def save_favorites():
    """Write the name of each favorite to a text file, one per line."""
    try:
        with open(FAVORITES_FILE, "w", encoding="utf-8") as file:
            for resource in FAVORITES:
                file.write(resource["name"] + "\n")
    except OSError:
        print("Sorry, your favorites could not be saved.")

# Load favorites from a file
def load_favorites():
    """Read saved names and rebuild the FAVORITES list from resources."""
    try:
        with open(FAVORITES_FILE, "r", encoding="utf-8") as file:
            for line in file:
                name = line.strip()
                for resource in resources:
                    if resource["name"] == name and resource not in FAVORITES:
                        FAVORITES.append(resource)
        print(f"Loaded {len(FAVORITES)} saved favorite(s).")
    except FileNotFoundError:
        print("No saved favorites yet. Starting fresh.")

# Add a resource to favorites 
def add_to_favorites(resource):
    """ Add a resource to the favorites list unless it is already there."""
    if resource in FAVORITES:
        print(f"{resource['name']} is already in your favorites.")
    else:
        FAVORITES.append(resource)
        save_favorites()
        print(f"Added '{resource['name']}' to your favorites.")

def offer_to_save(results):
    """After showing results, let the user save one by its number."""
    if not results:
        return
    number = get_number("\nEnter a number to save to favorites, or press Enter to skip: ", 1, len(results))
    if number is None:
        return
    add_to_favorites(results[number - 1])

# View my favorite resources
def show_favorites():
    """ Show saved favorite resources, and let the user remove one"""
    print("\n=== My Favorite Resources ===")
    if not FAVORITES:
        print("You have no favorite resources yet. Save some from browse, category, or search screen.")
        return
    
    for number, resource in enumerate(FAVORITES, start=1):
        show_resource(resource, number)

    number = get_number("\nEnter a number to remove a favorite, or press Enter to go back: ", 1, len(FAVORITES))
    if number is None:
        return
    removed = FAVORITES.pop(number - 1)
    save_favorites()
    print(f"Removed '{removed['name']}' from your favorites.")

# Clean up text typed by the user
def clean_text(text):
    """Remove extra spaces and replace '|' so it can't break the file."""
    text = re.sub(r"\s+", " ", text)
    return text.strip().replace("|", "-")

# Ask for a phone number
def get_phone():
    """Ask for a phone like 325-942-2371, or allow it to be left blank."""
    while True:
        phone = input("Phone (like 325-942-2371, or press Enter to skip): ").strip()
        if phone == "":
            return "Not provided"
        if re.fullmatch(PHONE_PATTERN, phone):
            return phone
        print("Phone must look like 325-942-2371. Please try again.")

# Save custom resources to a file
def save_custom_resource(resource):
    """Add one resource to the end of the file, fields separated by '|'."""
    line = "|".join([
        resource["name"],
        resource["category"],
        resource["location"],
        resource["hours"],
        resource["contact"],
        resource["notes"],
    ])
    try:
        with open(CUSTOM_FILE, "a", encoding="utf-8") as file:
            file.write(line + "\n")
    except OSError:
        print("Sorry, your resource could not be saved.")

# Load custom resources from a file
def load_custom_resources():
    """Read each saved line and add it to resources. Skip damaged lines."""
    loaded = 0
    skipped = 0
    try:
        with open(CUSTOM_FILE, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                try:
                    parts = line.split("|")
                    if len(parts) != 6:
                        raise ValueError("wrong number of fields")
                    resource = {
                        "name": parts[0],
                        "category": parts[1],
                        "tags": [],
                        "location": parts[2],
                        "hours": parts[3],
                        "contact": parts[4],
                        "notes": parts[5],
                    }
                    resources.append(resource)
                    loaded += 1
                except ValueError:
                    skipped += 1
        print(f"Loaded {loaded} custom resource(s).")
        if skipped > 0:
            print(f"Skipped {skipped} damaged line(s) in {CUSTOM_FILE}.")
    except FileNotFoundError:
        print("No custom resources yet.")

# Add my own resource
def add_custom_resource():
    """Ask the user for each field, then save the new resource."""
    print("\n=== Add My Own Resource ===")

    name = clean_text(input("Name: "))
    while name == "":
        print("Name cannot be blank.")
        name = clean_text(input("Name: "))

    for number, category in enumerate(CATEGORIES, start=1):
        print(f"{number}. {category}")
    choice = get_number("Choose a category (or press Enter to cancel): ", 1, len(CATEGORIES))
    if choice is None:
        print("Cancelled. Nothing was added.")
        return
    category = CATEGORIES[choice - 1]

    location = clean_text(input("Location: "))
    hours = clean_text(input("Hours: "))
    phone = get_phone()
    notes = clean_text(input("Notes: "))

    resource = {
        "name": name,
        "category": category,
        "tags": [],
        "location": location,
        "hours": hours,
        "contact": phone,
        "notes": notes,
    }
    resources.append(resource)
    save_custom_resource(resource)
    print(f"Added '{name}' to Campus Compass.")
    show_resource(resource)

# Main function
def main():
    print("Welcome to Campus Compass!")
    load_custom_resources()
    load_favorites()
    running = True
    while running:
        show_menu()
        choice = input("Choose an option: ").strip()
        if choice == "1":
            show_emergency_help()
        elif choice == "2":
            browse_all_resources()
        elif choice == "3":
            find_resources_by_category()
        elif choice == "4":
            search_resources_by_keyword()
        elif choice == "5":
            show_favorites()
        elif choice == "6":
            add_custom_resource()
        elif choice == "7":
            print("Exiting Campus Compass...")
            running = False
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
