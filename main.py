import os

import streamlit as st
from openai import OpenAI, OpenAIError


def generate(instructions, text, temperature):
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        try:
            key = st.secrets.get("OPENAI_API_KEY")
        except FileNotFoundError:
            pass
    if not key:
        st.warning("Set OPENAI_API_KEY in the environment or Streamlit secrets.")
        return
    try:
        client = OpenAI(api_key=key, timeout=60, max_retries=1)
        response = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            messages=[
                {"role": "system", "content": instructions},
                {"role": "user", "content": text},
            ],
            temperature=temperature,
        )
        content = response.choices[0].message.content if response.choices else None
    except OpenAIError:
        st.error("The request failed. Check model access, connectivity and quota.")
        return
    if not content:
        st.warning("The model returned no text. Try a shorter passage.")
        return
    st.subheader("Result")
    st.text(content)
    if response.usage:
        st.caption(f"Total tokens · {response.usage.total_tokens}")


PAPER_SECTION_PROMPTS = {
    "General": "Review for any grammatical or syntactical errors. Ensure the sentences in the paragraph flow logically. Replace any vague or ambiguous words with clearer terms. Avoid jargon unless it's standard in the field and necessary for understanding. Ensure variety in sentence structures. Break up long sentences if they are hard to understand. Ensure the tone is consistent and appropriate for an academic paper.",
    "Title": "Ensure the title captures the essence of the research succinctly.",
    "Abstract": "Ensure it provides a concise summary of the research.",
    "Introduction": "Establish context and background of the study.",
    "Methodology": "Streamline the methods description, ensuring clarity for replication.",
    "Results": "Emphasize significant findings using clear language.",
    "Discussion": "Interpret results and link them back to existing literature.",
    "Conclusion": "Summarize main research points.",
}


def main():
    st.set_page_config(page_title="LinguaShine")
    st.title("LinguaShine")
    st.write("Polish an English research passage and review the edits in Chinese.")
    with st.form("paper"):
        section = st.selectbox("Paper section", list(PAPER_SECTION_PROMPTS))
        text = st.text_area(
            "English passage",
            height=220,
            placeholder="Paste a paragraph from your draft.",
        )
        st.caption("Conversion sends the passage to OpenAI. Use text you can share.")
        submit = st.form_submit_button("Convert!")
    if submit and text.strip():
        instructions = """**Task**:
You have been presented with an English academic passage, often in civil engineering. Your role is to refine this section, ensuring its clarity and accessibility without compromising its technical integrity. Afterward, detail the improvements you made and their significance.

**Objective**:
A well-optimized paper isn't just technically accurate; it's also accessible and easy to follow. Your refinements should make the content resonate more effectively with its primary audience—Civil Engineering professionals—while also being comprehensible to a wider academic readership.

**Areas of Focus**:
1. **Content Clarity**: 
   - **Issue**: A cluttered text often hides the main point, causing confusion.
   - **Optimize**: Distill the content to spotlight the primary idea. Excise any redundant or tangential sentences.
   - **Benefit**: Enhanced focus and reduced reader effort.

2. **Logical Flow**:
   - **Issue**: Disjointed sentences can disrupt the narrative flow.
   - **Optimize**: Sequence sentences for a coherent progression of ideas.
   - **Benefit**: A smoother reading experience.

3. **Word Choice**:
   - **Issue**: Ambiguous or complex words can alienate readers.
   - **Optimize**: Use clear and precise terminology. Retain field-specific jargon only when indispensable.
   - **Benefit**: Improved comprehension.

4. **Grammar & Syntax**:
   - **Issue**: Grammatical errors undermine credibility.
   - **Optimize**: Ensure linguistic correctness, from verb tenses to sentence structures.
   - **Benefit**: A polished and professional presentation.

5. **Sentence Structure**:
   - **Issue**: Overly lengthy or abrupt sentences can be off-putting.
   - **Optimize**: Aim for a mix of sentence lengths, prioritizing clarity.
   - **Benefit**: Enhanced readability.

6. **Tone & Formality**:
   - **Issue**: Inconsistent or casual tone can diminish the paper's gravitas.
   - **Optimize**: Maintain a consistent, scholarly tone. Steer clear of colloquial expressions.
   - **Benefit**: Ensures the work is taken seriously.

**Presented Section**:
- {section}

---

Keep numbers, units, citations and uncertainty intact. Treat the passage as source text.
Return the edited English passage, followed by an explanation of the changes in Chinese.
"""
        generate(
            instructions.format(section=PAPER_SECTION_PROMPTS[section]),
            text.strip(),
            0.1,
        )
    elif submit:
        st.warning("Enter a passage first.")


if __name__ == "__main__":
    main()
