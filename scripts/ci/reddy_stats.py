"""Print the Reddy Linux channel's public numbers for its latest uploads (read only), one TSV line per video.

Run by .github/workflows/reddy-stats.yml; the daily explainer task reads the log to choose the next topic."""
from mahanavi.config import get_settings
from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader

yt = YouTubeShortsUploader(get_settings())._build_service()  # noqa: SLF001
ch = yt.channels().list(part="snippet,statistics,contentDetails", mine=True).execute()["items"][0]
st = ch["statistics"]
print(f"STATS\tchannel\t{ch['snippet']['title']}\tsubscribers={st.get('subscriberCount')}\tviews={st.get('viewCount')}\tvideos={st.get('videoCount')}")
uploads = ch["contentDetails"]["relatedPlaylists"]["uploads"]
ids = [i["contentDetails"]["videoId"] for i in yt.playlistItems().list(part="contentDetails", playlistId=uploads, maxResults=50).execute()["items"]]
for v in yt.videos().list(part="snippet,statistics,contentDetails,status", id=",".join(ids)).execute()["items"]:
    s = v["statistics"]
    print("STATS\t" + "\t".join([v["snippet"]["publishedAt"], v["contentDetails"]["duration"], v["status"]["privacyStatus"],
                                 f"views={s.get('viewCount', 0)}", f"likes={s.get('likeCount', 0)}", f"comments={s.get('commentCount', 0)}",
                                 v["id"], v["snippet"]["title"]]))
