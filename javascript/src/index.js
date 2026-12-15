import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class VKClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-vk-js/0.1.0" });
    this["apps"] = (...args) => this.request("vk-apps", ...args);
    this["articles"] = (...args) => this.request("vk-articles", ...args);
    this["boardComments"] = (...args) => this.request("vk-board-comments", ...args);
    this["boardTopics"] = (...args) => this.request("vk-board-topics", ...args);
    this["catalogSection"] = (...args) => this.request("vk-catalog-section", ...args);
    this["cities"] = (...args) => this.request("vk-cities", ...args);
    this["citiesById"] = (...args) => this.request("vk-cities-by-id", ...args);
    this["clips"] = (...args) => this.request("vk-clips", ...args);
    this["countries"] = (...args) => this.request("vk-countries", ...args);
    this["groupAddresses"] = (...args) => this.request("vk-group-addresses", ...args);
    this["groupMembers"] = (...args) => this.request("vk-group-members", ...args);
    this["groupOnlineStatus"] = (...args) => this.request("vk-group-online-status", ...args);
    this["groups"] = (...args) => this.request("vk-groups", ...args);
    this["market"] = (...args) => this.request("vk-market", ...args);
    this["marketAlbums"] = (...args) => this.request("vk-market-albums", ...args);
    this["marketCategories"] = (...args) => this.request("vk-market-categories", ...args);
    this["marketComments"] = (...args) => this.request("vk-market-comments", ...args);
    this["marketItems"] = (...args) => this.request("vk-market-items", ...args);
    this["musicArtist"] = (...args) => this.request("vk-music-artist", ...args);
    this["musicCatalog"] = (...args) => this.request("vk-music-catalog", ...args);
    this["musicCurator"] = (...args) => this.request("vk-music-curator", ...args);
    this["musicPlaylist"] = (...args) => this.request("vk-music-playlist", ...args);
    this["musicQueue"] = (...args) => this.request("vk-music-queue", ...args);
    this["musicTracks"] = (...args) => this.request("vk-music-tracks", ...args);
    this["photos"] = (...args) => this.request("vk-photos", ...args);
    this["photosAll"] = (...args) => this.request("vk-photos-all", ...args);
    this["podcastEpisodes"] = (...args) => this.request("vk-podcast-episodes", ...args);
    this["resolve"] = (...args) => this.request("vk-resolve", ...args);
    this["schools"] = (...args) => this.request("vk-schools", ...args);
    this["status"] = (...args) => this.request("vk-status", ...args);
    this["universities"] = (...args) => this.request("vk-universities", ...args);
    this["userFollowers"] = (...args) => this.request("vk-user-followers", ...args);
    this["userFriends"] = (...args) => this.request("vk-user-friends", ...args);
    this["userGifts"] = (...args) => this.request("vk-user-gifts", ...args);
    this["userGroups"] = (...args) => this.request("vk-user-groups", ...args);
    this["userSubscriptions"] = (...args) => this.request("vk-user-subscriptions", ...args);
    this["users"] = (...args) => this.request("vk-users", ...args);
    this["videoAlbum"] = (...args) => this.request("vk-video-album", ...args);
    this["videoAlbums"] = (...args) => this.request("vk-video-albums", ...args);
    this["videoCatalog"] = (...args) => this.request("vk-video-catalog", ...args);
    this["videoComments"] = (...args) => this.request("vk-video-comments", ...args);
    this["videoSearch"] = (...args) => this.request("vk-video-search", ...args);
    this["videos"] = (...args) => this.request("vk-videos", ...args);
    this["wall"] = (...args) => this.request("vk-wall", ...args);
    this["wallComments"] = (...args) => this.request("vk-wall-comments", ...args);
    this["wallPosts"] = (...args) => this.request("vk-wall-posts", ...args);
    this["wallSearch"] = (...args) => this.request("vk-wall-search", ...args);
  }
}

export { VKClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default VKClient;
