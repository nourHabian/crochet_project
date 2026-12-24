# CrochetMate

**An AI-powered assistant for Amigurumi crochet tutorials.**

## Project Overview

CrochetMate is an AI-powered assistant designed to help Amigurumi crocheters save time when following YouTube tutorials.
It converts video transcripts into clear, structured written patterns.
It extracts the materials needed for each project, such as yarn colors and hook sizes, along with the crochet instructions organized by rounds, including stitch counts.
This allows users to follow the pattern easily without repeatedly watching or skipping through the video to find each step.
The project uses a youtube transcript extraction API, Gemini for pattern generation, and Python functions to validate stitch counts and results.

## Features

- **YouTube Transcript Extraction:** Extracts English transcripts from YouTube videos.
- **Transcript Cleaning:** Removes unnecessary elements such as music and applause markers.
- **AI-Powered Pattern Extraction:** Uses Gemini to convert transcripts into structured crochet patterns.
- **Materials Extraction:** Identifies materials such as yarn colors, hook sizes, scissors, and stuffing.
- **Parts Organization:** Separates the project into individual components, each with its own instructions and rounds.
- **Structured Output:** Organizes the extracted information into a predefined JSON schema.
- **Local Web Interface:** Provides a simple interface using Streamlit to enter video URLs and display the generated patterns.

## Technologies Used

- **Python:** Main programming language.
- **Google Gemini API:** Extracts and structures crochet patterns from transcripts.
- **YouTube Transcript API:** Retrieves video transcripts.
- **Streamlit:** Builds the local web interface.
- **python-dotenv:** Loads environment variables securely.

## How It Works

1. The user enters a YouTube video URL.
2. CrochetMate extracts the video's English transcript.
3. The transcript is cleaned and prepared for processing.
4. Gemini analyzes the transcript using crochet reference information and a predefined output schema.
5. Gemini generates a structured crochet pattern.
6. The application displays the extracted materials, parts, instructions, rounds, and notes through the Streamlit interface.

## Project Structure

```text
crochet_project/
│
├── app.py                 # Streamlit web interface
├── main.py                # Main application logic
├── pattern_schema.py      # Structured output schema
├── crochet_notes.py       # Crochet reference information
├── validators.py          # Stitch count validation functions
├── requirements.txt       # Project dependencies
└── .env                   # API key configuration
```

## Installation and Setup

### 1. Extract the project

Download the ZIP file and extract the project folder.

### 2. Create a virtual environment

Open a terminal inside the project folder and run:

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows:**

```cmd
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.env` file in the main project folder:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with a valid Gemini API key.

## Running the Application

Run the following command:

```bash
streamlit run app.py
```

Open the local URL shown in the terminal, usually:

```text
http://localhost:8501
```

The application runs locally on your computer and does not require deployment or web hosting.
---

**CrochetMate — Making Amigurumi patterns easier to follow!**