import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_core.tools import tool

## Set up the Streamlit app
st.set_page_config(page_title="Text To Math Problem Solver And Data Search Assistant", page_icon="🧮")
st.title("Text To Math Problem Solver Using Llama 3.1")

groq_api_key = st.sidebar.text_input(label="Groq API Key", type="password")

if not groq_api_key:
    st.info("Please add your Groq API key to continue")
    st.stop()

llm = ChatGroq(model="llama-3.1-8b-instant", groq_api_key=groq_api_key)

## Define tools
@tool
def calculator(expression: str) -> str:
    """A tool for solving mathematical expressions. Only input mathematical expression."""
    try:
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Error: {str(e)}"

@tool
def wikipedia_search(query: str) -> str:
    """A tool for searching Wikipedia for information on various topics."""
    try:
        wikipedia = WikipediaAPIWrapper()
        return wikipedia.run(query)
    except Exception as e:
        return f"Error searching Wikipedia: {str(e)}"

## Create the chat interface
if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {"role": "assistant", "content": "Hi, I'm a Math chatbot who can answer all your math questions!"}
    ]

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg['content'])

## User input
question = st.text_area(
    "Enter your question:",
    "I have 5 bananas and 7 grapes. I eat 2 bananas and give away 3 grapes. Then I buy a dozen apples and 2 packs of blueberries. Each pack of blueberries contains 25 berries. How many total pieces of fruit do I have at the end?"
)

if st.button("Find my answer"):
    if question:
        with st.spinner("Generating response..."):
            st.session_state.messages.append({"role": "user", "content": question})
            st.chat_message("user").write(question)

            # Create prompt template
            prompt = ChatPromptTemplate.from_messages([
                ("system", "You are a helpful math assistant. Solve the problem step by step."),
                ("human", "{input}")
            ])
            
            chain = prompt | llm
            
            try:
                response = chain.invoke({"input": question}).content
                st.session_state.messages.append({'role': 'assistant', "content": response})
                st.write('### Response:')
                st.success(response)
            except Exception as e:
                st.error(f"Error: {str(e)}")
    else:
        st.warning("Please enter a question")









