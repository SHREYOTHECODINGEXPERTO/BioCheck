
import re
import streamlit as st
import joblib
import pandas as pd

st.set_page_config(page_title="BioCheck | Dating Bio Classifier", layout="centered")

@st.cache_resource
def load_model():
    return joblib.load("dating_bio_model.joblib")

model = load_model()

RED_PATTERNS = [r"\bonly here for (?:lust|sex|hookups?)\b", r"\b(?:friends with benefits|fwb)\b", r"\bno strings attached\b", r"\b(?:hookups? only|looking for hookups?|here for hookups?)\b", r"\b(?:one night stands?|booty calls?)\b", r"\b(?:casual dating only|nothing serious)\b", r"\b(?:no commitment|not looking to commit|not ready for commitment|not ready to commit|not into commitment|not interested in commitment)\b", r"\bnot emotionally available\b", r"\bemotionally unavailable\b", r"\bi don't do commitment\b", r"\bi avoid commitment\b", r"\bi (?:love|enjoy) ghosting(?: people)?\b", r"\bi ghost people\b", r"\bi (?:love|enjoy) manipulating people\b", r"\bi manipulate people\b", r"\bi (?:love|enjoy) cheating\b", r"\bi cheat on people\b", r"\bi ignore boundaries\b", r"\bi control my partner\b", r"\byou must obey me\b", r"\bknow your place\b"]
POSITIVE_PATTERNS = [r"\bnot looking for hookups?\b", r"\bnot interested in casual dating\b", r"\bnot here for sex\b", r"\bdon't want (?:friends with benefits|fwb|hookups?)\b", r"\bno hookups for me\b", r"\bnot into casual dating\b", r"\blooking for (?:a )?(?:serious relationship|something serious|a real relationship)\b", r"\bwant (?:a )?(?:serious relationship|something serious|a real relationship)\b"]
GREEN_PATTERNS = [r"\bemotionally available\b", r"\bintentional dating\b", r"\bmeaningful connection\b", r"\bready for commitment\b", r"\bclear communication\b", r"\bmutual respect\b", r"\bemotional maturity\b", r"\bhealthy boundaries\b", r"\btrust and honesty\b", r"\baccountability\b", r"\bconsistent effort\b", r"\brespect(?:ing)? boundaries\b", r"\bgrowing together\b", r"\bbuild something real\b", r"\bkindness\b", r"\bempathy\b", r"\bloyalty\b", r"\bhonest communication\b"]
ANTI_PATTERNS = [r"\bi hate ghosting\b", r"\bi dislike ghosting\b", r"\bno ghosting\b", r"\bi hate manipulation\b", r"\bi dislike manipulation\b", r"\bno manipulation\b", r"\bi don't believe in cheating\b", r"\bno cheating\b", r"\bi don't manipulate people\b", r"\bi don't ghost people\b"]
AFFECTION_PATTERNS = [r"\bpookie(?: bear)?\b", r"\bcutie patootie\b", r"\bmy person\b", r"\bfavourite human\b", r"\bfavorite human\b", r"\bsunshine\b", r"\bsweetheart\b", r"\blovebug\b", r"\bhopeless romantic\b", r"\bsoftie\b"]
HISTORY_RE = re.compile(r"\b(?:used to|in the past|previously|once|back then|my ex|past relationship|years ago)\b", re.I)

def find(patterns, sentence):
    return [p for p in patterns if re.search(p, sentence, re.I)]

def rule_analysis(text):
    red, green, affection = [], [], []
    sentences = [s.strip().lower() for s in re.split(r"(?<=[.!?])\s+|[\n;]+", str(text)) if s.strip()]
    for s in sentences:
        past = bool(HISTORY_RE.search(s))
        positive = find(POSITIVE_PATTERNS, s)
        anti = find(ANTI_PATTERNS, s)
        good = find(GREEN_PATTERNS, s)
        if re.search(r"\bnot\s+(?:emotionally available|ready for commitment)\b", s):
            good = []
        cute = find(AFFECTION_PATTERNS, s)
        green += positive + anti + good
        affection += cute
        if past:
            continue
        rejected = bool(positive) or bool(anti) or bool(re.search(r"\b(?:hate|dislike|against|don't support|do not support)\b.{0,35}\b(?:ghosting|manipulation|cheating)\b", s))
        if not rejected:
            red += find(RED_PATTERNS, s)
    red, green, affection = list(dict.fromkeys(red)), list(dict.fromkeys(green)), list(dict.fromkeys(affection))
    if red and green:
        label, reason = "Generic", "Mixed signals detected. Manual review recommended."
    elif red:
        label, reason = "Red Flag", "Potentially concerning wording or relationship-intention signal detected."
    elif green:
        label, reason = "Green Flag", "Positive relationship-intention or respectful-communication wording detected."
    else:
        label, reason = None, "No strong rule-based signal found; ML fallback used."
    return label, reason, red, green, affection

st.title("BioCheck")
st.subheader("Dating Profile Tone Classifier")
st.write("A text-pattern analysis tool using TF-IDF, Logistic Regression, and context-aware phrase checks.")
bio = st.text_area("Enter a dating profile bio", placeholder="Paste the dating bio here...", height=160)
if st.button("Analyze Bio", type="primary", use_container_width=True):
    if not bio.strip():
        st.warning("Please enter a bio first.")
    else:
        probabilities = model.predict_proba([bio.strip()])[0]
        labels = model.classes_
        ml_label = str(labels[probabilities.argmax()])
        rule_label, reason, red, green, affection = rule_analysis(bio)
        label = rule_label or ml_label
        st.markdown("### Prediction")
        if label == "Red Flag": st.error(label)
        elif label == "Green Flag": st.success(label)
        else: st.info(label)
        st.caption(reason)
        st.metric("ML model's top score", f"{float(probabilities.max())*100:.1f}%")
        st.caption("The ML score is not recalculated by the rule layer and is not a probability that a person is good, bad, safe, or unsafe.")
        if red: st.markdown("**Potential concern signals**\n\n" + "\n".join(f"- `{x}`" for x in red))
        if green: st.markdown("**Positive wording signals**\n\n" + "\n".join(f"- `{x}`" for x in green))
        if affection: st.markdown("**Affectionate slang detected**\n\n" + "\n".join(f"- `{x}`" for x in affection))
        st.markdown("### Category-wise ML scores")
        score_data = pd.DataFrame({"Category": labels, "Model score (%)": probabilities*100}).set_index("Category")
        st.bar_chart(score_data)
        st.dataframe(score_data.round(2), use_container_width=True)
        st.caption("Casual dating is not inherently bad. Labels describe wording and possible compatibility signals, not someone's character. Review context manually.")
st.markdown("---")
st.caption("BioCheck | Python, Scikit-learn, TF-IDF, Logistic Regression and Streamlit")
