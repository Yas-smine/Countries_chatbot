# Importing necessary libraries
import streamlit as st

data = {
    "France": {
        "Capital": "Paris",
        "Continent": "Europe",
        "Population": "67 million",
        "Language": "French",
        "Currency": "Euro",
        "Fact": "France is known for its art, cuisine, and the Eiffel Tower."
    },
    "Japan": {
        "Capital": "Tokyo",
        "Continent": "Asia",
        "Population": "125 million",
        "Language": "Japanese",
        "Currency": "Yen",
        "Fact": "Japan is famous for technology, anime, and cherry blossoms."
    },
    "Brazil": {
        "Capital": "Brasília",
        "Continent": "South America",
        "Population": "214 million",
        "Language": "Portuguese",
        "Currency": "Brazilian Real",
        "Fact": "Brazil has the Amazon rainforest and is famous for football and Carnival."
    },
    "Canada": {
        "Capital": "Ottawa",
        "Continent": "North America",
        "Population": "39 million",
        "Language": "English and French",
        "Currency": "Canadian Dollar",
        "Fact": "Canada has the longest coastline in the world."
    },
    "Egypt": {
        "Capital": "Cairo",
        "Continent": "Africa",
        "Population": "110 million",
        "Language": "Arabic",
        "Currency": "Egyptian Pound",
        "Fact": "Egypt is home to the ancient pyramids and the Nile River."
    },
    "Australia": {
        "Capital": "Canberra",
        "Continent": "Oceania",
        "Population": "26 million",
        "Language": "English",
        "Currency": "Australian Dollar",
        "Fact": "Australia is known for kangaroos, beaches, and the Great Barrier Reef."
    },
    "Italy": {
        "Capital": "Rome",
        "Continent": "Europe",
        "Population": "60 million",
        "Language": "Italian",
        "Currency": "Euro",
        "Fact": "Italy is famous for its history, pasta, and the Colosseum."
    },
    "India": {
        "Capital": "New Delhi",
        "Continent": "Asia",
        "Population": "1.4 billion",
        "Language": "Hindi and English",
        "Currency": "Indian Rupee",
        "Fact": "India is known for the Taj Mahal and its diverse culture."
    },
    "Germany": {
        "Capital": "Berlin",
        "Continent": "Europe",
        "Population": "84 million",
        "Language": "German",
        "Currency": "Euro",
        "Fact": "Germany is known for its engineering, cars, and Oktoberfest."
    },
    "South Africa": {
        "Capital": "Pretoria",
        "Continent": "Africa",
        "Population": "61 million",
        "Language": "11 official languages",
        "Currency": "South African Rand",
        "Fact": "South Africa is known as the 'Rainbow Nation' for its diversity."
    },
    "United States": {
        "Capital": "Washington, D.C.",
        "Continent": "North America",
        "Population": "335 million",
        "Language": "English",
        "Currency": "US Dollar",
        "Fact": "The U.S. is known for innovation, Hollywood, and national parks."
    },
    "China": {
        "Capital": "Beijing",
        "Continent": "Asia",
        "Population": "1.4 billion",
        "Language": "Mandarin Chinese",
        "Currency": "Yuan (Renminbi)",
        "Fact": "China has the Great Wall and a rich ancient history."
    },
    "Spain": {
        "Capital": "Madrid",
        "Continent": "Europe",
        "Population": "48 million",
        "Language": "Spanish",
        "Currency": "Euro",
        "Fact": "Spain is known for flamenco music, beaches, and festivals."
    },
    "Mexico": {
        "Capital": "Mexico City",
        "Continent": "North America",
        "Population": "129 million",
        "Language": "Spanish",
        "Currency": "Mexican Peso",
        "Fact": "Mexico is known for tacos, ancient Mayan ruins, and Day of the Dead."
    },
    "Turkey": {
        "Capital": "Ankara",
        "Continent": "Europe and Asia",
        "Population": "86 million",
        "Language": "Turkish",
        "Currency": "Turkish Lira",
        "Fact": "Turkey bridges Europe and Asia and is known for Istanbul and Turkish tea."
    }
}


# The chatbot Logic:
def chatbot(question):
    question = question.lower()
    for country, info in data.items():
        if country.lower() in question:
            if "capital" in question:
                return f"The capital of {country} is {info['Capital']}."
            elif "continent" in question:
                return f"{country} is located in {info['Continent']}."
            else:
                return f"Here's something about {country}: {info['Fact']}"
    return "Sorry, I don't have information about that country."


# Creating a Streamlit Interface:
# Create a Streamlit app
def main():
    st.title("🌍 Country Info Chatbot")
    st.write("Hi! Ask me about countries, capitals, and interesting facts.")
    # Get the user's question
    question = st.text_input("You:")
    # Create a button to submit the question
    if st.button("Submit"):
        # Call the chatbot function with the question and display the response
        response = chatbot(question)
        st.write("Chatbot: " + response)
if __name__ == "__main__":
    main()