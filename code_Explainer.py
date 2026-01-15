import streamlit as st
import google.generativeai as genai
import os


#configures the Gemini API with the provided key
def configure_gemini(api_key):
    try:
        genai.configure(api_key=api_key)
        return True
    except Exception as e:
        st.error(f"Error configuring API: (e)")

        return False

#sends the code to gemini and gets a line by line explaination 
def get_explaination(code_snippet,language):

     #udsing the highly capable Gemini 2.5 flash for speed and accuracy
    model = genai.GenerativeModel('gemini-2.5-flash')

    #Crafted prompt to ensure structured output
    prompt = f"""

    You are an expert programming instructor.Please explain the following (language) code snippet clearly and concisely.

    Structure your response exactly as follows:

    1.**Summary**:A 1-2 sentence high level overvies of what the code does.

    2.**Line-by-Line-Breakdown**:Go through the code and explain what each significant line is doing.Use bullet points.

    3.**key concepts**: Breifly list the main programming concepts used(eg., loops, recursion,list,comprehensions).

    Code Snippet: 

    ```

    {code_snippet}

    ```

    """
    try:
        with st.spinner("Analyzing code..."):
            response = model.generate_content(prompt)
            return response.text
    except Exception as e:
        return f"Error generating explaination:(e)"
    

#page configuration

st.set_page_config(
    page_title = "Code Explainer with Gemini",
    page_icon="--",
    layout = "wide",

)
def main():
    #--side bar for setting--
    with st.sidebar:
        st.header("Settings")

        #try to load API key from environmet variable first
        default_key = os.getenv("GOOGLE_API_KEY","")
        api_key = st.text_input(
            "Enter the Google Gemini API key",
            value = default_key,
            type = "password",
            help="Get your key rame from https://aistudio.google.com/app/apikey")
        
        st.markdown("---")
        st.markdown(
            "Built with [Streamlit]{https://streamlit.io}and"
            "[Google Gemini](https://deeepmind.google/technologies/gemini/)."
        )
    #main content area
    st.title("My AI Code Explainer")
    st.markdown("paste a snippet of code below and I'll explain line-by-line.")

    col1,col2 = st.columns([1,1])

    with col1:
        st.subheader("Input Code")
        language = st.selectbox(
            "Select Language (OPtional helper)",
            ["Python","JavaScript","Java","C++","HTML/CSS","SQL","Other"]
        )
        code_input = st.text_area(
            "Paste your code here:",
            height = 400,
            placeholder = "def hello_worls():\n    print('Hello, Streamlit!')"
            )
        
        analyze_button = st.button("Explain Code", type="primary", use_container_width=True)

    with col2:
        st.subheader("Explaination")

        if analyze_button:

            if not api_key:
                st.warning("Please enter your Gemini API key in the sidebar to proceed.")
            elif not code_input:
                st.warning("Please paste some code to analyze.")
            else:
                if configure_gemini(api_key):
                    explaination = get_explaination(code_input, language)
                    st.markdown(explaination)


                    #optional: Expander to see raw JSON if needed for debugging
                    #with st.expander("View Raw Response");

                    #st.write(explaination)



if __name__ == "__main__":
    main()















