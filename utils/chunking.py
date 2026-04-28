import nltk
from nltk.tokenize import sent_tokenize

def chunk_text(text, max_words=80):
    try:
        sentences = sent_tokenize(text)
    except LookupError:
        nltk.download('punkt')
        sentences = sent_tokenize(text)

    chunks = []
    current = []

    for sent in sentences:
        if len(" ".join(current + [sent]).split()) <= max_words:
            current.append(sent)
        else:
            chunks.append(" ".join(current))
            current = [sent]

    if current:
        chunks.append(" ".join(current))

    return chunks