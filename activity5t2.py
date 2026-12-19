corpus = ["AI is transformative", "data is fuel for AI"]

def build_vocab_index(corpus):
    text = [
        word
        for doc in corpus
        for word in doc.lower().split()
    ]

    unique_tokens = sorted(set(text))

    return {
        text: {
            "token_id": index,
            "char_len": len(text)
        }
        for index, text in enumerate(unique_tokens)
    }

result = build_vocab_index(corpus)
print(result)
