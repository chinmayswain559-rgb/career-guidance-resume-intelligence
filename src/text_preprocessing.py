"""NLP preprocessing: cleaning, tokenization, stop-word removal, stemming."""
import re
from nltk.stem import PorterStemmer

STOP_WORDS = set("""a an the and or but if then of to in on at for with by from as is are was were be been
this that these those it its i me my we our you your he she they them their will can could should would
have has had do does did not no yes so than too very also about into over under more most such other
""".split())

stemmer = PorterStemmer()


def clean_text(text):
    """Lowercase and remove extra symbols (keeps + # . for c++, c#, node.js)."""
    text = text.lower()
    text = re.sub(r"http\S+|www\.\S+", " ", text)
    text = re.sub(r"[^a-z0-9+#.\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def tokenize(text):
    """Split text into word tokens."""
    return [t.strip(".") for t in clean_text(text).split() if t.strip(".")]


def remove_stop_words(tokens):
    return [t for t in tokens if t not in STOP_WORDS and len(t) > 1]


def stem_tokens(tokens):
    return [stemmer.stem(t) for t in tokens]


def preprocess(text):
    """Full pipeline: clean -> tokenize -> remove stop words -> stem. Returns one string."""
    return " ".join(stem_tokens(remove_stop_words(tokenize(text))))
