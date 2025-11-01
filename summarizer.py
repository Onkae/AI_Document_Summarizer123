from gensim.summarization import summarize

def summarize_text(text):
    try:
        summary = summarize(text, word_count=100)
        if summary.strip() == '':
            summary = text[:500]
    except:
        summary = text[:500]
    return summary
