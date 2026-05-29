import re
import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.metrics.pairwise import cosine_similarity
st.set_page_config(
    page_title="AI FAQ Chatbot",
    page_icon="🤖",
    layout="wide"
)

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 45%, #0f172a 100%);
        color: #e2e8f0;
    }
    .stButton>button {
        background-color: #2563eb;
        color: white;
    }
    .stTextInput>div>div>input {
        background-color: #1e293b;
        color: #e2e8f0;
    }
    .stTextArea>div>div>textarea {
        background-color: #1e293b;
        color: #e2e8f0;
    }
    div[data-testid="stSidebar"] {
        background: rgba(15, 23, 42, 0.9);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

@st.cache_data
def load_faq(path):
    return pd.read_csv(path)

@st.cache_data
def build_vectorizer(texts):
    return TfidfVectorizer(ngram_range=(1, 2)).fit(texts)

def preprocess_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    tokens = [token for token in text.split() if token and token not in stop_words]
    return " ".join(tokens)

def get_answer(query, vectorizer, faq_vectors, faq_subset):
    cleaned = preprocess_text(query)
    user_vector = vectorizer.transform([cleaned])
    similarities = cosine_similarity(user_vector, faq_vectors)
    best_match = similarities.argmax()
    confidence = float(similarities[0][best_match])
    if confidence > 0.30:
        return faq_subset.iloc[best_match]["Answer"], "FAQ Database", confidence

    return "Sorry, I couldn't understand your question. Please try rephrasing it.", "FAQ Database", confidence

def get_suggested_questions(query, faq_subset, limit=3):
    questions = faq_subset["Question"].dropna().tolist()
    if not questions:
        return []

    cleaned_query = preprocess_text(query)
    if not cleaned_query:
        return questions[:limit]

    query_tokens = set(cleaned_query.split())
    ranked_questions = []

    for question in questions:
        cleaned_question = preprocess_text(question)
        question_tokens = set(cleaned_question.split())
        overlap_score = len(query_tokens & question_tokens)
        contains_score = 1 if cleaned_query in cleaned_question else 0

        if overlap_score or contains_score:
            ranked_questions.append((contains_score, overlap_score, question))

    ranked_questions.sort(key=lambda item: (-item[0], -item[1], item[2]))
    return [question for _, _, question in ranked_questions[:limit]]

stop_words = set(ENGLISH_STOP_WORDS)

faq = load_faq("faq.csv")

if "Category" in faq.columns:
    categories = sorted(faq["Category"].unique())
else:
    categories = ["Hospital"]

st.title("🏥 AI FAQ Chatbot")
st.write("Ask a question and the AI-powered FAQ bot will find the best answer from the selected domain.")
st.info("FAQ-only mode: answers are returned from the selected domain's FAQ dataset.")

with st.sidebar:
    st.header("Chatbot Settings")
    domain = st.selectbox("Choose Domain", categories)
    st.write("---")
    st.markdown(
        "**How it works:** NLP preprocessing → TF-IDF vectorization → cosine similarity → best FAQ answer."
    )

if "user_query" not in st.session_state:
    st.session_state.user_query = ""

if "query_input" not in st.session_state:
    st.session_state.query_input = st.session_state.user_query

if "selected_suggestion" not in st.session_state:
    st.session_state.selected_suggestion = ""

def update_query():
    st.session_state.user_query = st.session_state.query_input

def select_suggestion(suggestion):
    st.session_state.selected_suggestion = suggestion

if st.session_state.selected_suggestion:
    st.session_state.query_input = st.session_state.selected_suggestion
    st.session_state.user_query = st.session_state.selected_suggestion
    st.session_state.selected_suggestion = ""

st.subheader("💡 Suggested Questions")
faq_subset = faq[faq["Category"] == domain].reset_index(drop=True)
clean_questions = faq_subset["Question"].apply(preprocess_text)
if faq_subset.empty:
    st.warning(f"No FAQs available for domain '{domain}'. Please choose another domain.")
    vectorizer = None
    faq_vectors = None
else:
    vectorizer = build_vectorizer(clean_questions)
    faq_vectors = vectorizer.transform(clean_questions)

query = st.text_input(
    "Ask your question",
    key="query_input",
    on_change=update_query
)

suggestions = get_suggested_questions(query, faq_subset)
for i, suggestion in enumerate(suggestions):
    st.button(
        suggestion,
        key=f"suggestion_{domain}_{i}",
        on_click=select_suggestion,
        args=(suggestion,)
    )

if query and not suggestions:
    st.caption("No matching FAQ questions found for the typed keywords.")

if st.button("Send") and query:
    if vectorizer is None or faq_vectors is None:
        st.error("Cannot find answers because the selected domain has no FAQ entries.")
    else:
        answer, source, confidence = get_answer(query, vectorizer, faq_vectors, faq_subset)
        st.chat_message("user").write(query)
        st.chat_message("assistant").write(answer)
        st.success(f"Answered from FAQ Database (Confidence: {confidence:.2f})")

    with st.expander("Best matched FAQ"):
        if faq_vectors is not None and confidence > 0.30:
            best_match = cosine_similarity(vectorizer.transform([preprocess_text(query)]), faq_vectors).argmax()
            st.write(f"**Q:** {faq_subset.iloc[best_match]['Question']}")
            st.write(f"**A:** {faq_subset.iloc[best_match]['Answer']}")
        else:
            st.write("No strong FAQ match found for this query.")

if not query:
    st.info("Type your question above and click Send to get an AI-enhanced FAQ answer.")
