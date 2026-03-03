import pytchat
import sys

# معرف الفيديو المباشر المؤكد
video_id = "6_9ZiuONXt0"

def start_sync():
    print(f"[*] Connecting to YouTube Live: {video_id}")
    try:
        chat = pytchat.create(video_id=video_id)
        
        while chat.is_alive():
            for c in chat.get().items:
                # الكود المطلوب تماماً
                print(f"{c.author.name}: {c.message}")
                sys.stdout.flush()
                
    except Exception as e:
        print(f"[!] Error: {e}")

if __name__ == "__main__":
    start_sync()
