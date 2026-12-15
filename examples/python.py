import os

from crawlora_vk import VKClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with VKClient(api_key=api_key) as client:
    music_artist = client.music_artist(artist_id='morgenshtern')
    print('music_artist', music_artist)
    music_playlist = client.music_playlist(owner_id=-147845620, playlist_id=2949)
    print('music_playlist', music_playlist)
