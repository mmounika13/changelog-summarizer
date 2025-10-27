from transformers import pipeline

# Load summarization model once
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def summarize_commits(commits: list[str]) -> str:
    text = " ".join(commits)
    # HuggingFace summarizer has token limit, so chunk text
    if len(text) < 50:
        return "No significant changes."
    summary = summarizer(text, max_length=60, min_length=20, do_sample=False)
    return summary[0]['summary_text']
