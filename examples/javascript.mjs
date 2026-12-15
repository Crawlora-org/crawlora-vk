import { VKClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new VKClient({ apiKey });

  const musicArtist = await client.musicArtist({ artist_id: "morgenshtern" });
  console.log("musicArtist", musicArtist);
  const musicPlaylist = await client.musicPlaylist({ owner_id: -147845620, playlist_id: 2949 });
  console.log("musicPlaylist", musicPlaylist);
