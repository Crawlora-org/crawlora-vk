import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class VKClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  apps(params?: OperationParamsMap["vk-apps"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  articles(params: OperationParamsMap["vk-articles"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  boardComments(params: OperationParamsMap["vk-board-comments"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  boardTopics(params: OperationParamsMap["vk-board-topics"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  catalogSection(params: OperationParamsMap["vk-catalog-section"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cities(params: OperationParamsMap["vk-cities"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  citiesById(params: OperationParamsMap["vk-cities-by-id"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  clips(params: OperationParamsMap["vk-clips"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  countries(params?: OperationParamsMap["vk-countries"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  groupAddresses(params: OperationParamsMap["vk-group-addresses"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  groupMembers(params: OperationParamsMap["vk-group-members"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  groupOnlineStatus(params: OperationParamsMap["vk-group-online-status"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  groups(params: OperationParamsMap["vk-groups"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  market(params: OperationParamsMap["vk-market"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  marketAlbums(params: OperationParamsMap["vk-market-albums"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  marketCategories(params?: OperationParamsMap["vk-market-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  marketComments(params: OperationParamsMap["vk-market-comments"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  marketItems(params: OperationParamsMap["vk-market-items"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  musicArtist(params: OperationParamsMap["vk-music-artist"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  musicCatalog(params?: OperationParamsMap["vk-music-catalog"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  musicCurator(params: OperationParamsMap["vk-music-curator"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  musicPlaylist(params: OperationParamsMap["vk-music-playlist"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  musicQueue(params: OperationParamsMap["vk-music-queue"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  musicTracks(params: OperationParamsMap["vk-music-tracks"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  photos(params: OperationParamsMap["vk-photos"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  photosAll(params: OperationParamsMap["vk-photos-all"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  podcastEpisodes(params: OperationParamsMap["vk-podcast-episodes"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  resolve(params: OperationParamsMap["vk-resolve"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  schools(params: OperationParamsMap["vk-schools"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  status(params?: OperationParamsMap["vk-status"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  universities(params: OperationParamsMap["vk-universities"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  userFollowers(params: OperationParamsMap["vk-user-followers"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  userFriends(params: OperationParamsMap["vk-user-friends"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  userGifts(params: OperationParamsMap["vk-user-gifts"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  userGroups(params: OperationParamsMap["vk-user-groups"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  userSubscriptions(params: OperationParamsMap["vk-user-subscriptions"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  users(params: OperationParamsMap["vk-users"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  videoAlbum(params: OperationParamsMap["vk-video-album"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  videoAlbums(params: OperationParamsMap["vk-video-albums"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  videoCatalog(params?: OperationParamsMap["vk-video-catalog"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  videoComments(params: OperationParamsMap["vk-video-comments"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  videoSearch(params: OperationParamsMap["vk-video-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  videos(params?: OperationParamsMap["vk-videos"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  wall(params?: OperationParamsMap["vk-wall"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  wallComments(params: OperationParamsMap["vk-wall-comments"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  wallPosts(params: OperationParamsMap["vk-wall-posts"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  wallSearch(params?: OperationParamsMap["vk-wall-search"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  apps(params?: OperationParamsMap["vk-apps"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  articles(params: OperationParamsMap["vk-articles"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  boardComments(params: OperationParamsMap["vk-board-comments"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  boardTopics(params: OperationParamsMap["vk-board-topics"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  catalogSection(params: OperationParamsMap["vk-catalog-section"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cities(params: OperationParamsMap["vk-cities"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  citiesById(params: OperationParamsMap["vk-cities-by-id"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  clips(params: OperationParamsMap["vk-clips"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  countries(params?: OperationParamsMap["vk-countries"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  groupAddresses(params: OperationParamsMap["vk-group-addresses"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  groupMembers(params: OperationParamsMap["vk-group-members"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  groupOnlineStatus(params: OperationParamsMap["vk-group-online-status"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  groups(params: OperationParamsMap["vk-groups"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  market(params: OperationParamsMap["vk-market"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  marketAlbums(params: OperationParamsMap["vk-market-albums"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  marketCategories(params?: OperationParamsMap["vk-market-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  marketComments(params: OperationParamsMap["vk-market-comments"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  marketItems(params: OperationParamsMap["vk-market-items"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  musicArtist(params: OperationParamsMap["vk-music-artist"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  musicCatalog(params?: OperationParamsMap["vk-music-catalog"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  musicCurator(params: OperationParamsMap["vk-music-curator"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  musicPlaylist(params: OperationParamsMap["vk-music-playlist"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  musicQueue(params: OperationParamsMap["vk-music-queue"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  musicTracks(params: OperationParamsMap["vk-music-tracks"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  photos(params: OperationParamsMap["vk-photos"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  photosAll(params: OperationParamsMap["vk-photos-all"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  podcastEpisodes(params: OperationParamsMap["vk-podcast-episodes"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  resolve(params: OperationParamsMap["vk-resolve"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  schools(params: OperationParamsMap["vk-schools"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  status(params?: OperationParamsMap["vk-status"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  universities(params: OperationParamsMap["vk-universities"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  userFollowers(params: OperationParamsMap["vk-user-followers"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  userFriends(params: OperationParamsMap["vk-user-friends"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  userGifts(params: OperationParamsMap["vk-user-gifts"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  userGroups(params: OperationParamsMap["vk-user-groups"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  userSubscriptions(params: OperationParamsMap["vk-user-subscriptions"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  users(params: OperationParamsMap["vk-users"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  videoAlbum(params: OperationParamsMap["vk-video-album"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  videoAlbums(params: OperationParamsMap["vk-video-albums"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  videoCatalog(params?: OperationParamsMap["vk-video-catalog"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  videoComments(params: OperationParamsMap["vk-video-comments"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  videoSearch(params: OperationParamsMap["vk-video-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  videos(params?: OperationParamsMap["vk-videos"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  wall(params?: OperationParamsMap["vk-wall"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  wallComments(params: OperationParamsMap["vk-wall-comments"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  wallPosts(params: OperationParamsMap["vk-wall-posts"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  wallSearch(params?: OperationParamsMap["vk-wall-search"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  apps(...args: OperationRequestArgs<"vk-apps">): Promise<OperationResponseMap["vk-apps"]>;
  articles(...args: OperationRequestArgs<"vk-articles">): Promise<OperationResponseMap["vk-articles"]>;
  boardComments(...args: OperationRequestArgs<"vk-board-comments">): Promise<OperationResponseMap["vk-board-comments"]>;
  boardTopics(...args: OperationRequestArgs<"vk-board-topics">): Promise<OperationResponseMap["vk-board-topics"]>;
  catalogSection(...args: OperationRequestArgs<"vk-catalog-section">): Promise<OperationResponseMap["vk-catalog-section"]>;
  cities(...args: OperationRequestArgs<"vk-cities">): Promise<OperationResponseMap["vk-cities"]>;
  citiesById(...args: OperationRequestArgs<"vk-cities-by-id">): Promise<OperationResponseMap["vk-cities-by-id"]>;
  clips(...args: OperationRequestArgs<"vk-clips">): Promise<OperationResponseMap["vk-clips"]>;
  countries(...args: OperationRequestArgs<"vk-countries">): Promise<OperationResponseMap["vk-countries"]>;
  groupAddresses(...args: OperationRequestArgs<"vk-group-addresses">): Promise<OperationResponseMap["vk-group-addresses"]>;
  groupMembers(...args: OperationRequestArgs<"vk-group-members">): Promise<OperationResponseMap["vk-group-members"]>;
  groupOnlineStatus(...args: OperationRequestArgs<"vk-group-online-status">): Promise<OperationResponseMap["vk-group-online-status"]>;
  groups(...args: OperationRequestArgs<"vk-groups">): Promise<OperationResponseMap["vk-groups"]>;
  market(...args: OperationRequestArgs<"vk-market">): Promise<OperationResponseMap["vk-market"]>;
  marketAlbums(...args: OperationRequestArgs<"vk-market-albums">): Promise<OperationResponseMap["vk-market-albums"]>;
  marketCategories(...args: OperationRequestArgs<"vk-market-categories">): Promise<OperationResponseMap["vk-market-categories"]>;
  marketComments(...args: OperationRequestArgs<"vk-market-comments">): Promise<OperationResponseMap["vk-market-comments"]>;
  marketItems(...args: OperationRequestArgs<"vk-market-items">): Promise<OperationResponseMap["vk-market-items"]>;
  musicArtist(...args: OperationRequestArgs<"vk-music-artist">): Promise<OperationResponseMap["vk-music-artist"]>;
  musicCatalog(...args: OperationRequestArgs<"vk-music-catalog">): Promise<OperationResponseMap["vk-music-catalog"]>;
  musicCurator(...args: OperationRequestArgs<"vk-music-curator">): Promise<OperationResponseMap["vk-music-curator"]>;
  musicPlaylist(...args: OperationRequestArgs<"vk-music-playlist">): Promise<OperationResponseMap["vk-music-playlist"]>;
  musicQueue(...args: OperationRequestArgs<"vk-music-queue">): Promise<OperationResponseMap["vk-music-queue"]>;
  musicTracks(...args: OperationRequestArgs<"vk-music-tracks">): Promise<OperationResponseMap["vk-music-tracks"]>;
  photos(...args: OperationRequestArgs<"vk-photos">): Promise<OperationResponseMap["vk-photos"]>;
  photosAll(...args: OperationRequestArgs<"vk-photos-all">): Promise<OperationResponseMap["vk-photos-all"]>;
  podcastEpisodes(...args: OperationRequestArgs<"vk-podcast-episodes">): Promise<OperationResponseMap["vk-podcast-episodes"]>;
  resolve(...args: OperationRequestArgs<"vk-resolve">): Promise<OperationResponseMap["vk-resolve"]>;
  schools(...args: OperationRequestArgs<"vk-schools">): Promise<OperationResponseMap["vk-schools"]>;
  status(...args: OperationRequestArgs<"vk-status">): Promise<OperationResponseMap["vk-status"]>;
  universities(...args: OperationRequestArgs<"vk-universities">): Promise<OperationResponseMap["vk-universities"]>;
  userFollowers(...args: OperationRequestArgs<"vk-user-followers">): Promise<OperationResponseMap["vk-user-followers"]>;
  userFriends(...args: OperationRequestArgs<"vk-user-friends">): Promise<OperationResponseMap["vk-user-friends"]>;
  userGifts(...args: OperationRequestArgs<"vk-user-gifts">): Promise<OperationResponseMap["vk-user-gifts"]>;
  userGroups(...args: OperationRequestArgs<"vk-user-groups">): Promise<OperationResponseMap["vk-user-groups"]>;
  userSubscriptions(...args: OperationRequestArgs<"vk-user-subscriptions">): Promise<OperationResponseMap["vk-user-subscriptions"]>;
  users(...args: OperationRequestArgs<"vk-users">): Promise<OperationResponseMap["vk-users"]>;
  videoAlbum(...args: OperationRequestArgs<"vk-video-album">): Promise<OperationResponseMap["vk-video-album"]>;
  videoAlbums(...args: OperationRequestArgs<"vk-video-albums">): Promise<OperationResponseMap["vk-video-albums"]>;
  videoCatalog(...args: OperationRequestArgs<"vk-video-catalog">): Promise<OperationResponseMap["vk-video-catalog"]>;
  videoComments(...args: OperationRequestArgs<"vk-video-comments">): Promise<OperationResponseMap["vk-video-comments"]>;
  videoSearch(...args: OperationRequestArgs<"vk-video-search">): Promise<OperationResponseMap["vk-video-search"]>;
  videos(...args: OperationRequestArgs<"vk-videos">): Promise<OperationResponseMap["vk-videos"]>;
  wall(...args: OperationRequestArgs<"vk-wall">): Promise<OperationResponseMap["vk-wall"]>;
  wallComments(...args: OperationRequestArgs<"vk-wall-comments">): Promise<OperationResponseMap["vk-wall-comments"]>;
  wallPosts(...args: OperationRequestArgs<"vk-wall-posts">): Promise<OperationResponseMap["vk-wall-posts"]>;
  wallSearch(...args: OperationRequestArgs<"vk-wall-search">): Promise<OperationResponseMap["vk-wall-search"]>;
}
export { VKClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default VKClient;
