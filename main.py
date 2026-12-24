from youtube_transcript_api import YouTubeTranscriptApi
from urllib.parse import urlparse, parse_qs
from google.genai import types
from google import genai
from pattern_schema import pattern_schema
from crochet_notes import notes
from dotenv import load_dotenv
from youtube_transcript_api._errors import (RequestBlocked, IpBlocked)
import re
import os
import json


def extract_video_id(url):
    parsed_url = urlparse(url)

    if parsed_url.hostname in ["youtu.be", "www.youtu.be"]:
        return parsed_url.path.strip("/")

    if parsed_url.hostname and "youtube.com" in parsed_url.hostname:
        if parsed_url.path == "/watch":
            return parse_qs(parsed_url.query).get("v", [None])[0]

        if parsed_url.path.startswith(("/shorts/", "/embed/", "/live/")):
            return parsed_url.path.split("/")[2]

    return None


def get_transcript(video_url):
    video_id = extract_video_id(video_url)

    if not video_id:
        raise ValueError("Invalid YouTube URL")

    youtube_api = YouTubeTranscriptApi()

    transcript = youtube_api.fetch(
        video_id,
        languages=["en"]
    )

    transcript_text = " ".join(
        snippet.text for snippet in transcript
    )

    cleaned_text = clean_transcript(transcript_text)

    return cleaned_text

def clean_transcript(text):
    cleaned_text = re.sub(r"\[.*?\]", "", text)
    cleaned_text = re.sub(r"\s+", " ", cleaned_text)

    return cleaned_text.strip()


def generate_pattern(transcript):
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key not found.")

    client = genai.Client(api_key=api_key)

    # Convert crochet notes into readable text
    reference_text = "\n\n".join(
        f"{topic}:\n{information}"
        for topic, information in notes.items()
    )

    prompt = f"""
    You are CrochetMate, an AI assistant specialized in Amigurumi crochet.

    Your task is to extract a complete crochet pattern from the
    following YouTube transcript.

    IMPORTANT:

    First, determine whether the transcript contains
    instructions for an Amigurumi crochet project.

    If the transcript is unrelated to Amigurumi crochet,
    do not generate a crochet pattern.

    Instead, return a clear message indicating
    that the video is not suitable for CrochetMate.

    CROCHET REFERENCE INFORMATION:
    {reference_text}

    IMPORTANT INSTRUCTIONS:

    1. Extract the project name if mentioned.
    2. Extract all materials, including yarn colors and hook size.
    3. Organize every crochet component separately.
    4. Give each component its own instructions.
    5. Extract rounds separately when applicable.
    6. Preserve the instructor's original crochet terminology.
    7. Do not invent missing instructions, materials, or stitch counts.
    8. Mark information as confirmed, inferred, or unknown.
    9. If information is missing, use null where appropriate
       and mark its status as unknown.
    10. Use the provided response schema.

    VIDEO TRANSCRIPT:
    {transcript}
    """

    config = types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=pattern_schema,
        temperature=0.2
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=config
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    pattern = json.loads(response.text)

    return pattern



def main():
    video_url = input("Enter YouTube video URL: ")

    try:
        transcript = get_transcript(video_url)

    except (RequestBlocked, IpBlocked):
        print(
            "\nYouTube is temporarily blocking transcript requests."
        )
        print(
            "Please try again later or provide the transcript manually."
        )
        return

    except Exception as error:
        print(f"\nCould not extract transcript: {error}")
        return

    try:
        print("\nSending transcript to Gemini...")

        pattern = generate_pattern(transcript)

        print("\n--- EXTRACTED CROCHET PATTERN ---\n")

        print(json.dumps(
            pattern,
            indent=4,
            ensure_ascii=False
        ))

    except Exception as error:
        print(f"\nGemini processing failed: {error}")


if __name__ == "__main__":
    main()