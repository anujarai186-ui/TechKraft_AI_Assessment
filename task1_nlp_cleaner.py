
import re
import json

STOP_WORDS = {
    "the", "is", "on", "and", "do", "i", "my", "to",
    "from", "or", "can", "how", "what", "after",
    "a", "an", "are", "of", "in", "for", "with",
    "it", "this", "that", "was", "be", "by"
}


def clean_tickets(tickets):
    """
    Clean helpdesk tickets by removing duplicates,
    invalid queries, HTML tags, and extra whitespace.
    """
    cleaned_tickets = []
    seen_ticket_ids = set()

    for ticket in tickets:
        ticket_id = ticket.get("ticket_id")

        if ticket_id in seen_ticket_ids:
            continue

        seen_ticket_ids.add(ticket_id)

        query = ticket.get("query")

        if query is None or not query.strip():
            continue

        query = re.sub(r"<[^>]+>", " ", query)
        query = " ".join(query.split())

        cleaned_ticket = ticket.copy()
        cleaned_ticket["query"] = query
        cleaned_tickets.append(cleaned_ticket)

    return cleaned_tickets


def preprocess_text(text):
    """
    Convert text into lowercase tokens and remove
    punctuation and common English stop words.
    """
    text = text.lower()
    words = re.findall(r"\b[a-z0-9]+\b", text)

    filtered_words = [
        word for word in words
        if word not in STOP_WORDS
    ]

    return filtered_words

def analyze_tickets(cleaned_tickets):
    category_counts = {}
    keyword_counts = {}

    for ticket in cleaned_tickets:
        # Count tickets by category
        category = ticket.get("category")
        category_counts[category] = category_counts.get(category, 0) + 1

        # Preprocess ticket query
        tokens = preprocess_text(ticket["query"])

        # Count keywords
        for word in tokens:
            keyword_counts[word] = keyword_counts.get(word, 0) + 1

        # Add tokens to ticket
        ticket["tokens"] = tokens

    # Get top 5 keywords
    top_keywords = sorted(
        keyword_counts.items(),
        key=lambda item: item[1],
        reverse=True
    )[:5]

    print("\nCategory Counts:")
    print(category_counts)

    print("\nTop 5 Keywords:")
    print(top_keywords)

    # Save results to JSON
    with open("data/cleaned_tickets.json", "w", encoding="utf-8") as file:
        json.dump(cleaned_tickets, file, indent=4)

    print("\nCleaned tickets saved successfully!")


# Load the original ticket dataset
with open("data/support_tickets.json", "r", encoding="utf-8") as file:
    tickets = json.load(file)

# Clean the tickets
cleaned_tickets = clean_tickets(tickets)

# Display the results
print("Original ticket count:", len(tickets))
print("Cleaned ticket count:", len(cleaned_tickets))

print("\nCleaned Tickets:")
for ticket in cleaned_tickets:
    print(ticket)
# Test text preprocessing
sample_text = "How do I reset my VPN password?"

tokens = preprocess_text(sample_text)

print("\nPreprocessed Tokens:")
print(tokens)  
# Analyze cleaned tickets
analyze_tickets(cleaned_tickets)