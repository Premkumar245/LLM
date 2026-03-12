import streamlit as st
from recipe_ai import RecipeAI
from nlp_processor import NLPProcessor

st.set_page_config(page_title="AI Recipe Generator", page_icon="🍳", layout="centered")

def main():
    st.title("👨‍🍳 Recipe Generator")
    st.write("Enter a dish name or ingredients you have, and let create a recipe for you.")

    recipe_bot = RecipeAI()
    nlp = NLPProcessor()

    col1, col2 = st.columns([3, 1])
    with col1:
        dish_input = st.text_input("What would you like to cook?", placeholder="e.g., Chicken Biryani or 'Tomato, Egg, Spice'")
    with col2:
        servings = st.number_input("How many members?", min_value=1, max_value=50, value=2)

    if st.button("Generate Recipe"):
        if not dish_input:
            st.warning("Please enter a dish name or ingredients.")
            return

        if not recipe_bot.api_key or recipe_bot.api_key == "your_api_key_here" or len(recipe_bot.api_key) < 10:
            st.error("🔑 API Key Missing: Please add your valid OpenRouter API Key to the .env file and restart the app.")
            st.info("Your .env file should look like: OPENROUTER_API_KEY=sk-or-v1-...")
            return

        with st.spinner(f"Chef is preparing a simple recipe for {servings} people..."):
            recipe = recipe_bot.generate_recipe(dish_input, servings)
            
            if "Error" in recipe:
                st.error(recipe)
            else:
                st.markdown("---")
                st.markdown(recipe)
                
                # NLP Analysis for demonstration
                with st.expander("🔍 Recipe Keyword Analysis (NLP)"):
                    keywords = nlp.get_keywords(recipe)
                    st.write(f"**Top keywords extracted using NLTK:**")
                    st.write(", ".join(keywords[:15]) + "...")
                    st.info(f"NLTK found {len(keywords)} significant words in this recipe.")

    st.markdown("---")

if __name__ == "__main__":
    main()