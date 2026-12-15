
# MEET THE CREATOR

# LIST - the data type I used to store my hobbies. ^ ^
hobbies = [
    "Volleyball",
    "Taekwondo",
    "Crocheting",
    "Social Media"
]


# TUPLE - the data type I used to store my interests. ^ ^
interests = (
    "Mathematics",
    "Science",
    "Public Speaking",
    "Literature",
)


# SET - the data type I used to store my favorite activities. ^ ^
Animes = {
    "Demon SLayer",
    "Attack on Titan",
    "Spy x Family",
    "Apothecary Diaries",
}


# DICTIONARY - To store my personal information and connect them with key and value pair. ^ ^
creator = {
    "name": "Toni🦋",

    "introduction": "Hello! ^ ^ Welcome the creator tab!. Here are some information about me. I hope you enjoy learning about me!",

    "dream": "My dream is to become a successful lawyer and entrepreneur. I want to help those in need and make a lasting impact on the world. <3 💜",

    "quote": " 'It's not a matter of can or cannot. This is something I have to do.' - Shinobu Kocho, Demon Slayer🦋💜"
}


# IMPORTS THE HTML DOCUMENT
from js import document


# FUNCTION TO DISPLAY INFORMATION
def display_text(element_id, information):

    element = document.getElementById(element_id)

    if element is not None:

        element.textContent = information

    else:

        print("Missing HTML element: " + element_id)


# DISPLAYS THE CREATOR'S NAME
display_text("name", creator["name"])


# DISPLAYS THE INTRODUCTION
display_text(
    "introduction",
    creator["introduction"]
)


# DISPLAYS THE HOBBIES
hobby_text = ""

for hobby in hobbies:

    hobby_text += "• " + hobby + "\n"

display_text("hobbies", hobby_text)


# DISPLAYS THE INTERESTS
interest_text = ""

for interest in interests:

    interest_text += "• " + interest + "\n"

display_text("Fav subjects", interest_text)


# DISPLAYS THE FAVORITE ACTIVITIES
favorite_text = ""

for favorite in sorted(Animes):

    favorite_text += "• " + favorite + "\n"

display_text("favorites", favorite_text)


# DISPLAYS THE DREAM
display_text("dream", creator["dream"])


# DISPLAYS THE FAVORITE QUOTE
display_text("quote", creator["quote"])


# CONFIRMS THAT THE PYTHON FILE RAN
print("MAIN.PY LOADED SUCCESSFULLY!")
