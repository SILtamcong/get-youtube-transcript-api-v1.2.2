from youtube_transcript_api._api import YouTubeTranscriptApi

link = "https://youtu.be/........."  # Thay đổi link video ở đây
video_id = link.split("/")[-1]   

print("Video ID:", video_id)

try:
    api = YouTubeTranscriptApi()   # tạo object
    transcript = api.fetch(video_id, languages=['en'])   # gọi fetch qua object

    # Ghi transcript ra file txt, chỉ lấy text
    with open("transcript11.txt", "w", encoding="utf-8") as f:
        for entry in transcript:
            f.write(entry.text + "\n")

    print("✅ Transcript đã được lưu vào transcript.txt")
except Exception as e:
    print("❌ Lỗi:", e)
