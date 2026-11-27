# TechKraft AI Intern Assessment

## Project Overview

This project contains two Python-based tasks developed as part of the TechKraft AI Internship Take-Home Assessment.

- **Task 1 – NLP Ticket Cleaner:** Cleans support tickets by removing duplicate IDs, invalid queries, HTML tags, and unnecessary whitespace. It also preprocesses text, counts ticket categories, identifies frequent keywords, and saves the processed data as JSON.
- **Task 2 – API Client:** Retrieves posts from a public API, transforms them into a structured document format, and handles common request errors with a fallback dataset.
- **Task 3 – AI Concepts:** Covers prompt engineering, Retrieval-Augmented Generation (RAG), document chunking, and prompt injection protection.

## Project Structure

```text
TechKraft_AI_Assessment/
│
├── data/
│   ├── cleaned_tickets.json
│   └── support_tickets.json
│
├── task1_nlp_cleaner.py
├── task2_api_client.py
├── ANSWERS.md
├── requirements.txt
├── README.md
└── .gitignore
```

## Technologies Used

- Python
- Requests
- Regular Expressions (re)
- JSON
- Logging
- Git and GitHub

## Setup Instructions

### 1. Clone the repository

```bash
git clone <https://github.com/anujarai186-ui/TechKraft_AI_Assessment.git>
cd TechKraft_AI_Assessment
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## How to Run

### Task 1: NLP Ticket Cleaner

```bash
python task1_nlp_cleaner.py
```

This script cleans the original support tickets, preprocesses queries, displays category statistics and frequent keywords, and generates `data/cleaned_tickets.json`.

### Task 2: API Client

```bash
python task2_api_client.py
```

This script fetches posts from JSONPlaceholder, transforms the first five posts into structured documents, and displays the results. If the API request fails, it uses mock documents as a fallback.

## Assumptions and Implementation Decisions

- The first occurrence of a ticket ID is retained when duplicates are found.
- Tickets with missing or whitespace-only queries are considered invalid.
- HTML tags and extra whitespace are removed before further processing.
- Text preprocessing uses lowercase conversion, tokenization, and a predefined set of common English stop words.
- The API client uses a 10-second timeout to avoid waiting indefinitely.
- Only the first five API posts are processed, as required by the assessment.
- Mock documents are used when the API request fails, allowing the script to demonstrate graceful fallback behaviour.

## Challenges and Learning

During development, I worked with Python virtual environments, dependency management, JSON data processing, and API error handling. I also learned how text preprocessing supports basic NLP workflows and how fallback mechanisms make applications more reliable.

The assessment helped me connect Python programming concepts with practical AI-related tasks, particularly data preparation, API integration, and responsible use of language models.