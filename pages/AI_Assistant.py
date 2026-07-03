import streamlit as st
from utils.ai import ask_ai

def ai_page():

    st.title("🤖 MamaShield AI Assistant")

    st.write(
        """
        Ask any pregnancy-related question.
        Our AI assistant provides general guidance and educational information.
        """
    )

    st.markdown("---")

    question = st.text_area(
        "💬 Ask your question",
        placeholder="Example: Can I eat pineapple during pregnancy?"
    )

    col1, col2 = st.columns([1, 4])

    with col1:

        ask = st.button("Ask AI")

    with col2:

        clear = st.button("Clear")

    if clear:

        st.rerun()

    if ask:

        if question.strip() == "":

            st.warning("Please enter a question.")

        else:

            with st.spinner("🤖 Thinking..."):

                try:

                    answer = ask_ai(question)

                    st.success("Response")

                    st.markdown(answer)

                except Exception as e:

                    st.error("Gemini API Error")

                    st.code(str(e))

    st.markdown("---")

    st.subheader("💡 Try asking")

    st.write("• Can I eat papaya?")
    st.write("• Is coffee safe during pregnancy?")
    st.write("• What foods increase iron?")
    st.write("• Can I travel in my second trimester?")
    st.write("• What are warning signs during pregnancy?")