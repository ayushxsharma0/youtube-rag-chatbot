
from youtube_transcript_api import YouTubeTranscriptApi
from langchain_core.documents import Document
from urllib.parse import urlparse, parse_qs


class YoutubeLoader:

    def __init__(self):
        self.ytt_api = YouTubeTranscriptApi()

    def extract_video_id(self, url):

        parsed_url = urlparse(url)

        if parsed_url.hostname in ["www.youtube.com", "youtube.com"]:
            return parse_qs(parsed_url.query).get("v", [None])[0]

        elif parsed_url.hostname == "youtu.be":
            return parsed_url.path.lstrip("/")

        return None

    def load(self, url):

        video_id = self.extract_video_id(url)

        if not video_id:
            raise ValueError("Invalid YouTube URL")

        transcript = self.ytt_api.fetch(video_id, languages=["hi", "en"])

        text = " ".join(
            snippet.text for snippet in transcript
        )

        document = Document(
            page_content=text,
            metadata={
                "source": url,
                "video_id": video_id
            }
        )

        return [document]
