import requests
import logging
# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)
def fetch_posts():
    """
    Fetch posts from JSONPlaceholder API.
    """
    url = "https://jsonplaceholder.typicode.com/posts"

    try:
        logger.info("Starting API request...")

        response = requests.get(url, timeout=10)

        response.raise_for_status()

        posts = response.json()

        logger.info("API request successful.")

        return posts[:5]

    except requests.exceptions.Timeout:
        logger.error("API request timed out.")

    except requests.exceptions.ConnectionError:
        logger.error("Connection error occurred.")

    except requests.exceptions.HTTPError as error:
        logger.error(f"HTTP error occurred: {error}")

    return None

def transform_posts(posts):
    """
    Transform API posts into RAG-friendly documents.
    """
    documents = []

    for post in posts:
        document = {
            "doc_id": post["id"],
            "title": post["title"].strip(),
            "content": post["body"].replace("\n", " ").strip(),
            "word_count": len(post["body"].split())
        }

        documents.append(document)

    return documents
def get_mock_documents():
    """
    Return mock documents when the API is unavailable.
    """
    logger.warning("Using fallback mock documents.")

    return [
        {
            "doc_id": 1,
            "title": "VPN Password Reset",
            "content": "Employees can reset their VPN password through the IT portal.",
            "word_count": 12
        },
        {
            "doc_id": 2,
            "title": "Remote Work Policy",
            "content": "Employees may work remotely according to company policy.",
            "word_count": 9
        }
    ]
def main():
    # Fetch posts from API
    posts = fetch_posts()

    # Use API data if available
    if posts:
        documents = transform_posts(posts)
    else:
        # Use fallback data if API fails
        documents = get_mock_documents()

    # Display documents
    print("\nFinal Documents:")
    for document in documents:
        print(document)


if __name__ == "__main__":
    main()