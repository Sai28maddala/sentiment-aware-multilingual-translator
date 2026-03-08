import streamlit as st
import sacrebleu

st.set_page_config(
    page_title="BLEU Score Evaluator",
    page_icon="📊",
    layout="centered"
)

st.title("📊 BLEU Score Evaluation Tool")

st.markdown("Evaluate translation quality using SacreBLEU.")

def compute_sentence_bleu(reference, prediction):
    bleu = sacrebleu.sentence_bleu(prediction, [reference])
    return bleu.score

def compute_corpus_bleu(references, predictions):
    bleu = sacrebleu.corpus_bleu(predictions, [references])
    return bleu.score

mode = st.radio(
    "Select Evaluation Mode",
    ["Sentence BLEU (Single Pair)", "Corpus BLEU (Multiple Sentences)"]
)

if mode == "Sentence BLEU (Single Pair)":

    reference = st.text_area("Reference (Ground Truth)", height=120)
    prediction = st.text_area("Model Prediction", height=120)

    if st.button("Compute BLEU Score"):

        if not reference.strip() or not prediction.strip():
            st.warning("Please enter both reference and prediction.")
        else:
            score = compute_sentence_bleu(reference, prediction)

            st.success(f"Sentence BLEU Score: {score:.2f}")

            st.progress(min(score / 100, 1.0))

else:

    st.markdown("Enter one sentence per line.")

    references_text = st.text_area("References (one per line)", height=150)
    predictions_text = st.text_area("Predictions (one per line)", height=150)

    if st.button("Compute Corpus BLEU"):

        references = [r.strip() for r in references_text.split("\n") if r.strip()]
        predictions = [p.strip() for p in predictions_text.split("\n") if p.strip()]

        if len(references) != len(predictions):
            st.error("Number of references and predictions must match.")
        elif len(references) == 0:
            st.warning("Please enter valid sentences.")
        else:
            score = compute_corpus_bleu(references, predictions)

            st.success(f"Corpus BLEU Score: {score:.2f}")

            st.progress(min(score / 100, 1.0))

st.markdown("---")
st.markdown("BLEU Score Range:")
st.markdown("""
- **0–20** → Poor Translation  
- **20–40** → Understandable  
- **40–60** → Good  
- **60–80** → Very Good  
- **80–100** → Excellent  
""")