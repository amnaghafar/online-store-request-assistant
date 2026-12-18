import streamlit as st

st.set_page_config(
    page_title="Online Store Request Assistant",
    page_icon="🛍️",
    layout="centered",
)

# Subtle custom styling (warm ivory, deep maroon, champagne gold accents)
st.markdown(
    """
    <style>
    .stApp {
        background-color: #FAF7F4;
    }
    .result-card {
        padding: 1.25rem 1.5rem;
        border-radius: 14px;
        margin-top: 1rem;
        border-left: 6px solid #7A1F3D;
        background-color: #FFFFFF;
        box-shadow: 0 4px 14px rgba(0, 0, 0, 0.06);
    }
    .badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 999px;
        font-size: 0.9rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }
    .badge-delivery {
        background-color: #E8F4F8;
        color: #0F5C73;
        border: 1px solid #B8DCE8;
    }
    .badge-returns {
        background-color: #FDF2E9;
        color: #9A4A10;
        border: 1px solid #F5D5B8;
    }
    .badge-product {
        background-color: #F4ECF7;
        color: #5B2C6F;
        border: 1px solid #DCC6E6;
    }
    .reply-text {
        color: #2C2C2C;
        font-size: 1.05rem;
        margin: 0.35rem 0 0 0;
    }
    .char-count {
        font-size: 0.82rem;
        color: #6B6B6B;
        text-align: right;
        margin-top: -0.6rem;
        margin-bottom: 0.6rem;
    }
    .stButton > button {
        border-radius: 10px;
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if "request_text" not in st.session_state:
    st.session_state.request_text = ""
if "history" not in st.session_state:
    st.session_state.history = []

CATEGORY_META = {
    "Delivery": {"icon": "🚚", "cls": "badge-delivery"},
    "Returns": {"icon": "🔄", "cls": "badge-returns"},
    "Product": {"icon": "📦", "cls": "badge-product"},
}


def classify_request(text: str) -> dict:
    lower = text.lower()
    if any(k in lower for k in ["parcel", "deliver", "shipping", "track", "arrived", "late", "courier", "order"]):
        return {
            "category": "Delivery",
            "reply": "Check the shipment tracking page.",
        }
    if any(k in lower for k in ["return", "refund", "exchange", "size", "damaged", "broken", "replace"]):
        return {
            "category": "Returns",
            "reply": "Review the return policy and start a return or exchange request.",
        }
    return {
        "category": "Product",
        "reply": "Check the product details or contact support.",
    }


def set_sample(text: str) -> None:
    st.session_state.request_text = text


# Sidebar
with st.sidebar:
    st.header("System Status")
    st.success("🟢 Service Online")
    st.caption("Running in standalone cloud mode")

    st.divider()
    st.subheader("About")
    st.write(
        "Routes fictional online store customer requests into **Delivery**, "
        "**Returns**, or **Product** categories and recommends a short next step."
    )
    st.caption("Tech Stack: Python · Streamlit · FastAPI · Pydantic · pytest")

    if st.session_state.history:
        st.divider()
        if st.button("Clear history", use_container_width=True):
            st.session_state.history = []
            st.rerun()

# Header
st.title("🛍️ Online Store Request Assistant")
st.write(
    "Enter a fictional customer request below (or pick a quick example) to classify "
    "it and get a recommended next step."
)

# Quick Sample Buttons
st.caption("Try a quick example:")
col1, col2, col3 = st.columns(3)
with col1:
    st.button(
        "🚚 Delivery example",
        use_container_width=True,
        on_click=set_sample,
        args=("My parcel has not arrived yet.",),
    )
with col2:
    st.button(
        "🔄 Returns example",
        use_container_width=True,
        on_click=set_sample,
        args=("Can I exchange this jacket for a larger size?",),
    )
with col3:
    st.button(
        "📦 Product example",
        use_container_width=True,
        on_click=set_sample,
        args=("What colors are available for this bag?",),
    )

# Input Box + Live Character Counter
message = st.text_area(
    "Describe your request",
    key="request_text",
    height=120,
    placeholder="e.g., My parcel has not arrived...",
)
char_len = len(message.strip())
st.markdown(
    f'<div class="char-count">{char_len} / 500 characters</div>',
    unsafe_allow_html=True,
)

# Classify Action
if st.button("Classify request", type="primary", use_container_width=True):
    if not 3 <= char_len <= 500:
        st.warning("Enter 3 to 500 characters.")
    else:
        with st.spinner("Classifying request..."):
            data = classify_request(message.strip())
            category = data["category"]
            reply = data["reply"]

            meta = CATEGORY_META.get(category, {"icon": "💬", "cls": "badge-product"})
            st.markdown(
                f"""
                <div class="result-card">
                    <span class="badge {meta['cls']}">{meta['icon']} {category}</span>
                    <p class="reply-text"><strong>Suggested next step:</strong> {reply}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            st.session_state.history.insert(
                0,
                {
                    "Request": message.strip(),
                    "Category": f"{meta['icon']} {category}",
                    "Next Step": reply,
                },
            )
            st.session_state.history = st.session_state.history[:5]

# Recent Requests History
if st.session_state.history:
    st.divider()
    st.subheader("Recent Requests")
    st.dataframe(
        st.session_state.history,
        use_container_width=True,
        hide_index=True,
    )

