# Crawlora VK API client for Java

The official Java client for Crawlora's hosted VK API. It exposes 47 endpoints covering public groups, profiles, clips, photos, music, podcasts, and marketplace data. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=vk-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=vk-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=vk-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=vk-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-vk</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=vk-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=vk-java-console) to get an API key.

```java
import net.crawlora.vk.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.musicArtist(Map.ofEntries(Map.entry("artist_id", "morgenshtern")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported VK API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-vk/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=vk-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-vk)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=vk-java-api-docs)
