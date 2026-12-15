package net.crawlora.vk;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the VK endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 47;
    public static final List<String> OPERATION_IDS = List.of(
            "vk-apps",
            "vk-articles",
            "vk-board-comments",
            "vk-board-topics",
            "vk-catalog-section",
            "vk-cities",
            "vk-cities-by-id",
            "vk-clips",
            "vk-countries",
            "vk-group-addresses",
            "vk-group-members",
            "vk-group-online-status",
            "vk-groups",
            "vk-market",
            "vk-market-albums",
            "vk-market-categories",
            "vk-market-comments",
            "vk-market-items",
            "vk-music-artist",
            "vk-music-catalog",
            "vk-music-curator",
            "vk-music-playlist",
            "vk-music-queue",
            "vk-music-tracks",
            "vk-photos",
            "vk-photos-all",
            "vk-podcast-episodes",
            "vk-resolve",
            "vk-schools",
            "vk-status",
            "vk-universities",
            "vk-user-followers",
            "vk-user-friends",
            "vk-user-gifts",
            "vk-user-groups",
            "vk-user-subscriptions",
            "vk-users",
            "vk-video-album",
            "vk-video-albums",
            "vk-video-catalog",
            "vk-video-comments",
            "vk-video-search",
            "vk-videos",
            "vk-wall",
            "vk-wall-comments",
            "vk-wall-posts",
            "vk-wall-search"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("vk-apps", new Operation("vk-apps", "GET", "/vk/apps", Map.ofEntries(Map.entry("filter", new Param("filter", "query", false, "string", List.of("recommended", "featured", "new"), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("extended", new Param("extended", "query", false, "boolean", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-articles", new Operation("vk-articles", "GET", "/vk/articles", Map.ofEntries(Map.entry("owner_id", new Param("owner_id", "query", true, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-board-comments", new Operation("vk-board-comments", "GET", "/vk/board/comments", Map.ofEntries(Map.entry("group_id", new Param("group_id", "query", true, "integer", List.of(), "csv")), Map.entry("topic_id", new Param("topic_id", "query", true, "integer", List.of(), "csv")), Map.entry("need_likes", new Param("need_likes", "query", false, "boolean", List.of(), "csv")), Map.entry("start_comment_id", new Param("start_comment_id", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("extended", new Param("extended", "query", false, "boolean", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("asc", "desc"), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-board-topics", new Operation("vk-board-topics", "GET", "/vk/board/topics", Map.ofEntries(Map.entry("group_id", new Param("group_id", "query", true, "integer", List.of(), "csv")), Map.entry("topic_ids", new Param("topic_ids", "query", false, "string", List.of(), "csv")), Map.entry("order", new Param("order", "query", false, "string", List.of("1", "2", "-1", "-2", "0"), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("extended", new Param("extended", "query", false, "boolean", List.of(), "csv")), Map.entry("preview", new Param("preview", "query", false, "string", List.of("0", "1", "2"), "csv")), Map.entry("preview_length", new Param("preview_length", "query", false, "integer", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-catalog-section", new Operation("vk-catalog-section", "GET", "/vk/catalog/section", Map.ofEntries(Map.entry("section_id", new Param("section_id", "query", true, "string", List.of(), "csv")), Map.entry("start_from", new Param("start_from", "query", false, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-cities", new Operation("vk-cities", "GET", "/vk/cities", Map.ofEntries(Map.entry("country_id", new Param("country_id", "query", true, "integer", List.of(), "csv")), Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("need_all", new Param("need_all", "query", false, "boolean", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-cities-by-id", new Operation("vk-cities-by-id", "GET", "/vk/cities/by-id", Map.ofEntries(Map.entry("city_ids", new Param("city_ids", "query", true, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-clips", new Operation("vk-clips", "GET", "/vk/clips", Map.ofEntries(Map.entry("owner_id", new Param("owner_id", "query", true, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("start_from", new Param("start_from", "query", false, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-countries", new Operation("vk-countries", "GET", "/vk/countries", Map.ofEntries(Map.entry("country_ids", new Param("country_ids", "query", false, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-group-addresses", new Operation("vk-group-addresses", "GET", "/vk/group/addresses", Map.ofEntries(Map.entry("group_id", new Param("group_id", "query", true, "integer", List.of(), "csv")), Map.entry("address_ids", new Param("address_ids", "query", false, "string", List.of(), "csv")), Map.entry("latitude", new Param("latitude", "query", false, "number", List.of(), "csv")), Map.entry("longitude", new Param("longitude", "query", false, "number", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("fields", new Param("fields", "query", false, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-group-members", new Operation("vk-group-members", "GET", "/vk/group/members", Map.ofEntries(Map.entry("group_id", new Param("group_id", "query", true, "string", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("id_asc", "id_desc"), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("fields", new Param("fields", "query", false, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-group-online-status", new Operation("vk-group-online-status", "GET", "/vk/group/online-status", Map.ofEntries(Map.entry("group_id", new Param("group_id", "query", true, "integer", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-groups", new Operation("vk-groups", "GET", "/vk/groups", Map.ofEntries(Map.entry("group_ids", new Param("group_ids", "query", true, "string", List.of(), "csv")), Map.entry("fields", new Param("fields", "query", false, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-market", new Operation("vk-market", "GET", "/vk/market", Map.ofEntries(Map.entry("owner_id", new Param("owner_id", "query", true, "integer", List.of(), "csv")), Map.entry("album_id", new Param("album_id", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("extended", new Param("extended", "query", false, "boolean", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-market-albums", new Operation("vk-market-albums", "GET", "/vk/market/albums", Map.ofEntries(Map.entry("owner_id", new Param("owner_id", "query", true, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-market-categories", new Operation("vk-market-categories", "GET", "/vk/market/categories", Map.ofEntries(Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-market-comments", new Operation("vk-market-comments", "GET", "/vk/market/comments", Map.ofEntries(Map.entry("owner_id", new Param("owner_id", "query", true, "integer", List.of(), "csv")), Map.entry("item_id", new Param("item_id", "query", true, "integer", List.of(), "csv")), Map.entry("need_likes", new Param("need_likes", "query", false, "boolean", List.of(), "csv")), Map.entry("start_comment_id", new Param("start_comment_id", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("asc", "desc"), "csv")), Map.entry("extended", new Param("extended", "query", false, "boolean", List.of(), "csv")), Map.entry("fields", new Param("fields", "query", false, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-market-items", new Operation("vk-market-items", "GET", "/vk/market/items", Map.ofEntries(Map.entry("item_ids", new Param("item_ids", "query", true, "string", List.of(), "csv")), Map.entry("extended", new Param("extended", "query", false, "boolean", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-music-artist", new Operation("vk-music-artist", "GET", "/vk/music/artist", Map.ofEntries(Map.entry("artist_id", new Param("artist_id", "query", true, "string", List.of(), "csv")), Map.entry("tab", new Param("tab", "query", false, "string", List.of("top_audios", "releases", "albums", "singles", "collections", "featuring_releases", "editorial_playlists", "related", "pages"), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-music-catalog", new Operation("vk-music-catalog", "GET", "/vk/music/catalog", Map.ofEntries(Map.entry("section", new Param("section", "query", false, "string", List.of("curators_genres"), "csv")), Map.entry("block", new Param("block", "query", false, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-music-curator", new Operation("vk-music-curator", "GET", "/vk/music/curator", Map.ofEntries(Map.entry("curator_id", new Param("curator_id", "query", true, "string", List.of(), "csv")), Map.entry("tab", new Param("tab", "query", false, "string", List.of("top_audios", "playlists"), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-music-playlist", new Operation("vk-music-playlist", "GET", "/vk/music/playlist", Map.ofEntries(Map.entry("owner_id", new Param("owner_id", "query", true, "integer", List.of(), "csv")), Map.entry("playlist_id", new Param("playlist_id", "query", true, "integer", List.of(), "csv")), Map.entry("access_key", new Param("access_key", "query", false, "string", List.of(), "csv")), Map.entry("extra_fields", new Param("extra_fields", "query", false, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-music-queue", new Operation("vk-music-queue", "GET", "/vk/music/queue", Map.ofEntries(Map.entry("source", new Param("source", "query", true, "string", List.of("playlist", "artist", "curator", "similar_track", "catalog", "wall"), "csv")), Map.entry("entity_id", new Param("entity_id", "query", true, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-music-tracks", new Operation("vk-music-tracks", "GET", "/vk/music/tracks", Map.ofEntries(Map.entry("audios", new Param("audios", "query", true, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-photos", new Operation("vk-photos", "GET", "/vk/photos", Map.ofEntries(Map.entry("owner_id", new Param("owner_id", "query", true, "integer", List.of(), "csv")), Map.entry("album_id", new Param("album_id", "query", true, "string", List.of(), "csv")), Map.entry("photo_ids", new Param("photo_ids", "query", false, "string", List.of(), "csv")), Map.entry("rev", new Param("rev", "query", false, "boolean", List.of(), "csv")), Map.entry("extended", new Param("extended", "query", false, "boolean", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-photos-all", new Operation("vk-photos-all", "GET", "/vk/photos/all", Map.ofEntries(Map.entry("owner_id", new Param("owner_id", "query", true, "integer", List.of(), "csv")), Map.entry("extended", new Param("extended", "query", false, "boolean", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("no_service_albums", new Param("no_service_albums", "query", false, "boolean", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-podcast-episodes", new Operation("vk-podcast-episodes", "GET", "/vk/podcast/episodes", Map.ofEntries(Map.entry("owner_id", new Param("owner_id", "query", true, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-resolve", new Operation("vk-resolve", "GET", "/vk/resolve", Map.ofEntries(Map.entry("screen_name", new Param("screen_name", "query", true, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-schools", new Operation("vk-schools", "GET", "/vk/schools", Map.ofEntries(Map.entry("city_id", new Param("city_id", "query", true, "integer", List.of(), "csv")), Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-status", new Operation("vk-status", "GET", "/vk/status", Map.ofEntries(Map.entry("user_id", new Param("user_id", "query", false, "integer", List.of(), "csv")), Map.entry("group_id", new Param("group_id", "query", false, "integer", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-universities", new Operation("vk-universities", "GET", "/vk/universities", Map.ofEntries(Map.entry("city_id", new Param("city_id", "query", true, "integer", List.of(), "csv")), Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-user-followers", new Operation("vk-user-followers", "GET", "/vk/user/followers", Map.ofEntries(Map.entry("user_id", new Param("user_id", "query", true, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("fields", new Param("fields", "query", false, "string", List.of(), "csv")), Map.entry("name_case", new Param("name_case", "query", false, "string", List.of("nom", "gen", "dat", "acc", "ins", "abl"), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-user-friends", new Operation("vk-user-friends", "GET", "/vk/user/friends", Map.ofEntries(Map.entry("user_id", new Param("user_id", "query", true, "integer", List.of(), "csv")), Map.entry("order", new Param("order", "query", false, "string", List.of("hints", "mobile", "name", "random", "smart"), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("fields", new Param("fields", "query", false, "string", List.of(), "csv")), Map.entry("name_case", new Param("name_case", "query", false, "string", List.of("nom", "gen", "dat", "acc", "ins", "abl"), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-user-gifts", new Operation("vk-user-gifts", "GET", "/vk/user/gifts", Map.ofEntries(Map.entry("user_id", new Param("user_id", "query", true, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-user-groups", new Operation("vk-user-groups", "GET", "/vk/user/groups", Map.ofEntries(Map.entry("user_id", new Param("user_id", "query", true, "integer", List.of(), "csv")), Map.entry("extended", new Param("extended", "query", false, "boolean", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "string", List.of(), "csv")), Map.entry("fields", new Param("fields", "query", false, "string", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-user-subscriptions", new Operation("vk-user-subscriptions", "GET", "/vk/user/subscriptions", Map.ofEntries(Map.entry("user_id", new Param("user_id", "query", true, "integer", List.of(), "csv")), Map.entry("extended", new Param("extended", "query", false, "boolean", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("fields", new Param("fields", "query", false, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-users", new Operation("vk-users", "GET", "/vk/users", Map.ofEntries(Map.entry("user_ids", new Param("user_ids", "query", true, "string", List.of(), "csv")), Map.entry("fields", new Param("fields", "query", false, "string", List.of(), "csv")), Map.entry("name_case", new Param("name_case", "query", false, "string", List.of("nom", "gen", "dat", "acc", "ins", "abl"), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-video-album", new Operation("vk-video-album", "GET", "/vk/video/album", Map.ofEntries(Map.entry("owner_id", new Param("owner_id", "query", true, "integer", List.of(), "csv")), Map.entry("album_id", new Param("album_id", "query", true, "integer", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-video-albums", new Operation("vk-video-albums", "GET", "/vk/video/albums", Map.ofEntries(Map.entry("owner_id", new Param("owner_id", "query", true, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("extended", new Param("extended", "query", false, "boolean", List.of(), "csv")), Map.entry("need_system", new Param("need_system", "query", false, "boolean", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-video-catalog", new Operation("vk-video-catalog", "GET", "/vk/video/catalog", Map.ofEntries(Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-video-comments", new Operation("vk-video-comments", "GET", "/vk/video/comments", Map.ofEntries(Map.entry("owner_id", new Param("owner_id", "query", true, "integer", List.of(), "csv")), Map.entry("video_id", new Param("video_id", "query", true, "integer", List.of(), "csv")), Map.entry("need_likes", new Param("need_likes", "query", false, "boolean", List.of(), "csv")), Map.entry("start_comment_id", new Param("start_comment_id", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("asc", "desc", "interest"), "csv")), Map.entry("extended", new Param("extended", "query", false, "boolean", List.of(), "csv")), Map.entry("fields", new Param("fields", "query", false, "string", List.of(), "csv")), Map.entry("comment_id", new Param("comment_id", "query", false, "integer", List.of(), "csv")), Map.entry("thread_items_count", new Param("thread_items_count", "query", false, "integer", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-video-search", new Operation("vk-video-search", "GET", "/vk/video/search", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("0", "1", "2"), "csv")), Map.entry("content_type", new Param("content_type", "query", false, "string", List.of("all", "video", "clip", "live", "author"), "csv")), Map.entry("hd", new Param("hd", "query", false, "boolean", List.of(), "csv")), Map.entry("duration", new Param("duration", "query", false, "string", List.of("any", "long", "short"), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-videos", new Operation("vk-videos", "GET", "/vk/videos", Map.ofEntries(Map.entry("owner_id", new Param("owner_id", "query", false, "integer", List.of(), "csv")), Map.entry("videos", new Param("videos", "query", false, "string", List.of(), "csv")), Map.entry("album_id", new Param("album_id", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("extended", new Param("extended", "query", false, "boolean", List.of(), "csv")), Map.entry("fields", new Param("fields", "query", false, "string", List.of(), "csv")), Map.entry("sort_album", new Param("sort_album", "query", false, "string", List.of("0", "1"), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-wall", new Operation("vk-wall", "GET", "/vk/wall", Map.ofEntries(Map.entry("owner_id", new Param("owner_id", "query", false, "integer", List.of(), "csv")), Map.entry("domain", new Param("domain", "query", false, "string", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "string", List.of("owner", "others", "all"), "csv")), Map.entry("extended", new Param("extended", "query", false, "boolean", List.of(), "csv")), Map.entry("fields", new Param("fields", "query", false, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-wall-comments", new Operation("vk-wall-comments", "GET", "/vk/wall/comments", Map.ofEntries(Map.entry("owner_id", new Param("owner_id", "query", true, "integer", List.of(), "csv")), Map.entry("post_id", new Param("post_id", "query", true, "integer", List.of(), "csv")), Map.entry("need_likes", new Param("need_likes", "query", false, "boolean", List.of(), "csv")), Map.entry("start_comment_id", new Param("start_comment_id", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("asc", "desc", "smart"), "csv")), Map.entry("preview_length", new Param("preview_length", "query", false, "integer", List.of(), "csv")), Map.entry("extended", new Param("extended", "query", false, "boolean", List.of(), "csv")), Map.entry("fields", new Param("fields", "query", false, "string", List.of(), "csv")), Map.entry("comment_id", new Param("comment_id", "query", false, "integer", List.of(), "csv")), Map.entry("thread_items_count", new Param("thread_items_count", "query", false, "integer", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-wall-posts", new Operation("vk-wall-posts", "GET", "/vk/wall/posts", Map.ofEntries(Map.entry("posts", new Param("posts", "query", true, "string", List.of(), "csv")), Map.entry("extended", new Param("extended", "query", false, "boolean", List.of(), "csv")), Map.entry("fields", new Param("fields", "query", false, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        operations.put("vk-wall-search", new Operation("vk-wall-search", "GET", "/vk/wall/search", Map.ofEntries(Map.entry("owner_id", new Param("owner_id", "query", false, "integer", List.of(), "csv")), Map.entry("domain", new Param("domain", "query", false, "string", List.of(), "csv")), Map.entry("query", new Param("query", "query", false, "string", List.of(), "csv")), Map.entry("owners_only", new Param("owners_only", "query", false, "boolean", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("extended", new Param("extended", "query", false, "boolean", List.of(), "csv")), Map.entry("fields", new Param("fields", "query", false, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ru", "uk", "be", "en", "es", "fi", "de", "it", "pt", "fr", "kz", "tr", "ja", "zh", "ko", "pl", "ar", "az", "hy", "ka", "uz", "ro", "bg", "sr", "hr", "cs", "sk", "el", "nl", "da", "et", "lv", "lt", "sv", "no", "tt", "ba", "cv", "tk", "sl", "hu", "he", "fa", "hi", "id", "ms", "th", "vi", "sah", "os"), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown VK operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object apps(Map<String, ?> params) { return request("vk-apps", params); }
    public Object articles(Map<String, ?> params) { return request("vk-articles", params); }
    public Object boardComments(Map<String, ?> params) { return request("vk-board-comments", params); }
    public Object boardTopics(Map<String, ?> params) { return request("vk-board-topics", params); }
    public Object catalogSection(Map<String, ?> params) { return request("vk-catalog-section", params); }
    public Object cities(Map<String, ?> params) { return request("vk-cities", params); }
    public Object citiesById(Map<String, ?> params) { return request("vk-cities-by-id", params); }
    public Object clips(Map<String, ?> params) { return request("vk-clips", params); }
    public Object countries(Map<String, ?> params) { return request("vk-countries", params); }
    public Object groupAddresses(Map<String, ?> params) { return request("vk-group-addresses", params); }
    public Object groupMembers(Map<String, ?> params) { return request("vk-group-members", params); }
    public Object groupOnlineStatus(Map<String, ?> params) { return request("vk-group-online-status", params); }
    public Object groups(Map<String, ?> params) { return request("vk-groups", params); }
    public Object market(Map<String, ?> params) { return request("vk-market", params); }
    public Object marketAlbums(Map<String, ?> params) { return request("vk-market-albums", params); }
    public Object marketCategories(Map<String, ?> params) { return request("vk-market-categories", params); }
    public Object marketComments(Map<String, ?> params) { return request("vk-market-comments", params); }
    public Object marketItems(Map<String, ?> params) { return request("vk-market-items", params); }
    public Object musicArtist(Map<String, ?> params) { return request("vk-music-artist", params); }
    public Object musicCatalog(Map<String, ?> params) { return request("vk-music-catalog", params); }
    public Object musicCurator(Map<String, ?> params) { return request("vk-music-curator", params); }
    public Object musicPlaylist(Map<String, ?> params) { return request("vk-music-playlist", params); }
    public Object musicQueue(Map<String, ?> params) { return request("vk-music-queue", params); }
    public Object musicTracks(Map<String, ?> params) { return request("vk-music-tracks", params); }
    public Object photos(Map<String, ?> params) { return request("vk-photos", params); }
    public Object photosAll(Map<String, ?> params) { return request("vk-photos-all", params); }
    public Object podcastEpisodes(Map<String, ?> params) { return request("vk-podcast-episodes", params); }
    public Object resolve(Map<String, ?> params) { return request("vk-resolve", params); }
    public Object schools(Map<String, ?> params) { return request("vk-schools", params); }
    public Object status(Map<String, ?> params) { return request("vk-status", params); }
    public Object universities(Map<String, ?> params) { return request("vk-universities", params); }
    public Object userFollowers(Map<String, ?> params) { return request("vk-user-followers", params); }
    public Object userFriends(Map<String, ?> params) { return request("vk-user-friends", params); }
    public Object userGifts(Map<String, ?> params) { return request("vk-user-gifts", params); }
    public Object userGroups(Map<String, ?> params) { return request("vk-user-groups", params); }
    public Object userSubscriptions(Map<String, ?> params) { return request("vk-user-subscriptions", params); }
    public Object users(Map<String, ?> params) { return request("vk-users", params); }
    public Object videoAlbum(Map<String, ?> params) { return request("vk-video-album", params); }
    public Object videoAlbums(Map<String, ?> params) { return request("vk-video-albums", params); }
    public Object videoCatalog(Map<String, ?> params) { return request("vk-video-catalog", params); }
    public Object videoComments(Map<String, ?> params) { return request("vk-video-comments", params); }
    public Object videoSearch(Map<String, ?> params) { return request("vk-video-search", params); }
    public Object videos(Map<String, ?> params) { return request("vk-videos", params); }
    public Object wall(Map<String, ?> params) { return request("vk-wall", params); }
    public Object wallComments(Map<String, ?> params) { return request("vk-wall-comments", params); }
    public Object wallPosts(Map<String, ?> params) { return request("vk-wall-posts", params); }
    public Object wallSearch(Map<String, ?> params) { return request("vk-wall-search", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
