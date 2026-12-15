# @crawlora-org/vk — VK API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted VK API.
It exposes 47 API endpoints for public groups, profiles, clips, photos, music, podcasts, and marketplace data through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=vk-javascript-homepage). It does not run a browser or scrape VK locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by VK or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=vk-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=vk-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=vk-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=vk-javascript-pricing)

## Install

```sh
npm install @crawlora-org/vk
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=vk-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=vk-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { VKClient } from "@crawlora-org/vk";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new VKClient({ apiKey });
const result1 = await client.musicArtist({ artist_id: "morgenshtern" });
console.log(result1);
const result2 = await client.musicPlaylist({ owner_id: -147845620, playlist_id: 2949 });
console.log(result2);
```

The client also exports `Client` as an alias for `VKClient`. Operation
methods are available directly in camelCase and through the `vk`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-vk/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-vk/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported VK API endpoints

This package exposes each route below as a direct method and through the `vk` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-vk/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/vk/apps` | `vk-apps` | List VK mini apps and games |
| `GET` | `/vk/articles` | `vk-articles` | List a VK owner's published articles |
| `GET` | `/vk/board/comments` | `vk-board-comments` | List comments in a VK discussion topic |
| `GET` | `/vk/board/topics` | `vk-board-topics` | List a VK community's discussion topics |
| `GET` | `/vk/catalog/section` | `vk-catalog-section` | Get one VK catalog section page |
| `GET` | `/vk/cities` | `vk-cities` | List or search VK cities |
| `GET` | `/vk/cities/by-id` | `vk-cities-by-id` | Get VK cities by id |
| `GET` | `/vk/clips` | `vk-clips` | List a VK owner's clips |
| `GET` | `/vk/countries` | `vk-countries` | List VK countries |
| `GET` | `/vk/group/addresses` | `vk-group-addresses` | List a VK community's addresses |
| `GET` | `/vk/group/members` | `vk-group-members` | List a VK community's members |
| `GET` | `/vk/group/online-status` | `vk-group-online-status` | Get a VK community's online status |
| `GET` | `/vk/groups` | `vk-groups` | Get VK communities |
| `GET` | `/vk/market` | `vk-market` | List a VK community's products |
| `GET` | `/vk/market/albums` | `vk-market-albums` | List a VK shop's product collections |
| `GET` | `/vk/market/categories` | `vk-market-categories` | List VK product categories |
| `GET` | `/vk/market/comments` | `vk-market-comments` | List comments on a VK product |
| `GET` | `/vk/market/items` | `vk-market-items` | Get VK products by id |
| `GET` | `/vk/music/artist` | `vk-music-artist` | Get a VK Music artist page |
| `GET` | `/vk/music/catalog` | `vk-music-catalog` | Get a VK Music catalog page |
| `GET` | `/vk/music/curator` | `vk-music-curator` | Get a VK Music curator page |
| `GET` | `/vk/music/playlist` | `vk-music-playlist` | Get a VK Music playlist or album |
| `GET` | `/vk/music/queue` | `vk-music-queue` | Get the VK Music play queue for a source |
| `GET` | `/vk/music/tracks` | `vk-music-tracks` | Get VK Music tracks by id |
| `GET` | `/vk/photos` | `vk-photos` | List photos in a VK album |
| `GET` | `/vk/photos/all` | `vk-photos-all` | List all photos of a VK user or community |
| `GET` | `/vk/podcast/episodes` | `vk-podcast-episodes` | List a VK community's podcast episodes |
| `GET` | `/vk/resolve` | `vk-resolve` | Resolve a VK screen name |
| `GET` | `/vk/schools` | `vk-schools` | List or search schools in a VK city |
| `GET` | `/vk/status` | `vk-status` | Get a VK user's or community's status text |
| `GET` | `/vk/universities` | `vk-universities` | List or search universities in a VK city |
| `GET` | `/vk/user/followers` | `vk-user-followers` | List a VK user's followers |
| `GET` | `/vk/user/friends` | `vk-user-friends` | List a VK user's friends |
| `GET` | `/vk/user/gifts` | `vk-user-gifts` | List the gifts a VK user received |
| `GET` | `/vk/user/groups` | `vk-user-groups` | List the communities a VK user belongs to |
| `GET` | `/vk/user/subscriptions` | `vk-user-subscriptions` | List a VK user's subscriptions |
| `GET` | `/vk/users` | `vk-users` | Get VK user profiles |
| `GET` | `/vk/video/album` | `vk-video-album` | Get one VK video album |
| `GET` | `/vk/video/albums` | `vk-video-albums` | List a VK owner's video albums |
| `GET` | `/vk/video/catalog` | `vk-video-catalog` | List VK Video categories |
| `GET` | `/vk/video/comments` | `vk-video-comments` | List comments on a VK video |
| `GET` | `/vk/video/search` | `vk-video-search` | Search VK videos |
| `GET` | `/vk/videos` | `vk-videos` | List a VK owner's videos |
| `GET` | `/vk/wall` | `vk-wall` | List posts on a VK wall |
| `GET` | `/vk/wall/comments` | `vk-wall-comments` | List comments on a VK wall post |
| `GET` | `/vk/wall/posts` | `vk-wall-posts` | Get VK wall posts by id |
| `GET` | `/vk/wall/search` | `vk-wall-search` | Search posts on a VK wall |

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
