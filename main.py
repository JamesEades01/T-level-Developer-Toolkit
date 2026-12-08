resources = [
    {
        "title": "Introduction to Python",
        "subject": "Computing",
        "difficulty": "Beginner"
    },
    {
        "title": "Introduction to Algebra",
        "subject": "Maths",
        "difficulty": "Easy"
    },
    {
        "title": "Introduction to Macbeth",
        "subject": "English",
        "difficulty": "Easy"
    },
    {
        "title": "Introduction to the solar system",
        "subject": "Science",
        "difficulty": "Easy"
    },
    {
        "title": "Introduction to Finance",
        "subject": "Business",
        "difficulty": "Hard"
    }
]

def display_resources():
    print("\nAll learning resources:")

    for resource in resources:
        print("Title:", resource["title"])
        print("Subject:", resource["subject"])
        print("Difficulty:", resource["difficulty"])
        print()

#filter resource by subject
def filter_by_subject():
    subject = input("Enter a subject to search for: ").strip().lower()
    found = False

    for resource in resources:
        if resource["subject"].lower() == subject:
            print("\nTitle:", resource["title"])
            print("Subject:", resource["subject"])
            print("Difficulty:", resource["difficulty"])
            found = True

        if not found:
            print("No resources found")

while True:
    print("\nLearning Resource Menu")
    print("1. Display all resources")
    print("2. Filter resources by subject")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        display_resources()

    elif choice == 2:
        filter_by_subject()

    elif choice == 3:
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1, 2, or 3.")






