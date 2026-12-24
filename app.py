
import streamlit as st

from main import get_transcript, generate_pattern


st.set_page_config(
    page_title="CrochetMate",
    page_icon="🧶",
    layout="centered"
)

st.title("🧶 CrochetMate")
st.write("Your AI Amigurumi Pattern Assistant")

st.divider()

video_url = st.text_input(
    "YouTube Video URL",
    placeholder="Paste your YouTube video link here..."
)

if st.button("Generate Pattern", type="primary"):

    if not video_url.strip():
        st.warning("Please enter a YouTube video URL.")

    else:
        try:
            with st.spinner("Extracting video transcript..."):
                transcript = get_transcript(video_url)

            with st.spinner("Gemini is generating your crochet pattern..."):
                pattern = generate_pattern(transcript)

            st.success("Pattern generated successfully!")

            st.divider()

            # Project name
            st.header(pattern.get("project_name") or "Amigurumi Pattern")

            # Materials
            st.subheader("🧶 Materials")

            for material in pattern.get("materials", []):
                name = material.get("name", "Unknown material")
                details = material.get("details")
                status = material.get("status", "unknown")

                text = f"**{name}**"

                if details:
                    text += f" — {details}"

                text += f"  \nStatus: `{status}`"

                st.markdown(f"- {text}")

            # Parts
            st.subheader("🧸 Crochet Parts")

            for part in pattern.get("parts", []):

                with st.expander(part.get("name", "Unnamed Part"), expanded=True):

                    # General instructions
                    instructions = part.get("instructions", [])

                    if instructions:
                        st.markdown("**General Instructions**")

                        for instruction in instructions:
                            st.write(f"- {instruction}")

                    # Rounds
                    rounds = part.get("rounds", [])

                    if rounds:
                        st.markdown("**Rounds**")

                        for round_data in rounds:
                            number = round_data.get("round_number")
                            instruction = round_data.get("instructions")
                            count = round_data.get("stitch_count")
                            status = round_data.get("status", "unknown")

                            st.markdown(f"**Round {number}**")

                            if instruction:
                                st.write(instruction)

                            if count is not None:
                                st.write(f"Stitch count: {count}")

                            st.caption(f"Status: {status}")

                            st.divider()

            # Notes
            notes = pattern.get("notes", [])

            if notes:
                st.subheader("📝 Important Notes")

                for note in notes:
                    st.write(f"- {note}")

        except Exception as error:
            error_message = str(error).lower()

            if "subtitles are disabled" in error_message:
                st.warning(
                    "No transcript is available for this video. "
                    "Please try an Amigurumi tutorial with subtitles."
                )

            else:
                st.error(
                    f"Something went wrong while processing the video: {error}"
                )
