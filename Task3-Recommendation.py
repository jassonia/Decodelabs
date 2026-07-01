# Advanced Recommendation System

# Recommendation Database
items = {
    "python": {
        "Courses": ["Python Crash Course", "Automate the Boring Stuff", "Python for Everybody"],
        "Projects": ["Calculator", "Student Management System", "Weather App"],
        "Tools": ["PyCharm", "VS Code", "Jupyter Notebook"]
    },

    "ai": {
        "Courses": ["Machine Learning", "Deep Learning", "Natural Language Processing"],
        "Projects": ["Chatbot", "Face Recognition", "Spam Detection"],
        "Tools": ["TensorFlow", "Scikit-Learn", "Google Colab"]
    },

    "web": {
        "Courses": ["HTML", "CSS", "JavaScript", "React"],
        "Projects": ["Portfolio Website", "E-Commerce Website", "Blog Website"],
        "Tools": ["VS Code", "Chrome DevTools", "GitHub"]
    },

    "java": {
        "Courses": ["Core Java", "Advanced Java", "Spring Boot"],
        "Projects": ["Bank Management System", "Library Management", "Online Quiz"],
        "Tools": ["IntelliJ IDEA", "Eclipse", "NetBeans"]
    },

    "data": {
        "Courses": ["Pandas", "NumPy", "Power BI", "SQL"],
        "Projects": ["Sales Dashboard", "Data Visualization", "COVID Data Analysis"],
        "Tools": ["Power BI", "Jupyter Notebook", "Excel"]
    }
}

print("=" * 60)
print("      PERSONALIZED RECOMMENDATION SYSTEM")
print("=" * 60)

print("\nAvailable Interests:")
for key in items:
    print("•", key.capitalize())

# User Name
name = input("\nEnter your name: ")

# Difficulty Level
level = input("Choose your level (Beginner/Intermediate/Advanced): ").capitalize()

# User Interests
user_input = input("\nEnter your interests (comma separated): ").lower()
interests = [x.strip() for x in user_input.split(",")]

recommended_courses = []
recommended_projects = []
recommended_tools = []

score = 0

for interest in interests:
    if interest in items:
        recommended_courses.extend(items[interest]["Courses"])
        recommended_projects.extend(items[interest]["Projects"])
        recommended_tools.extend(items[interest]["Tools"])
        score += 20
    else:
        print(f"\n'{interest}' is not available in our database.")

# Remove duplicates
recommended_courses = list(set(recommended_courses))
recommended_projects = list(set(recommended_projects))
recommended_tools = list(set(recommended_tools))

print("\n" + "=" * 60)
print("RECOMMENDATION REPORT")
print("=" * 60)

print("Name :", name)
print("Level:", level)
print("Selected Interests:", ", ".join(interests))

if score > 0:

    print("\nRecommended Courses:")
    for course in recommended_courses:
        print("✓", course)

    print("\nRecommended Projects:")
    for project in recommended_projects:
        print("✓", project)

    print("\nRecommended Tools:")
    for tool in recommended_tools:
        print("✓", tool)

    print("\nRecommendation Score:", score, "/100")

    # Personalized Suggestion
    print("\nPersonalized Advice")

    if level == "Beginner":
        print("- Start with the recommended courses.")
        print("- Practice basic projects.")
        print("- Learn one topic every day.")

    elif level == "Intermediate":
        print("- Build medium-level projects.")
        print("- Upload projects to GitHub.")
        print("- Learn frameworks and libraries.")

    elif level == "Advanced":
        print("- Work on real-world applications.")
        print("- Contribute to open-source projects.")
        print("- Prepare for technical interviews.")

else:
    print("No recommendations found.")

print("\nThank you for using the Recommendation System!")