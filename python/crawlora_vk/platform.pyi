from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelVkVkresponseDoc = TypedDict('ModelVkVkresponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

VkAppsResponse = ModelVkVkresponseDoc
VkAppsParams = TypedDict('VkAppsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'filter': NotRequired[Literal['recommended', 'featured', 'new']],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'extended': NotRequired[bool],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkArticlesResponse = ModelVkVkresponseDoc
VkArticlesParams = TypedDict('VkArticlesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'owner_id': Required[int],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkBoardCommentsResponse = ModelVkVkresponseDoc
VkBoardCommentsParams = TypedDict('VkBoardCommentsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'group_id': Required[int],
    'topic_id': Required[int],
    'need_likes': NotRequired[bool],
    'start_comment_id': NotRequired[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'extended': NotRequired[bool],
    'sort': NotRequired[Literal['asc', 'desc']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkBoardTopicsResponse = ModelVkVkresponseDoc
VkBoardTopicsParams = TypedDict('VkBoardTopicsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'group_id': Required[int],
    'topic_ids': NotRequired[str],
    'order': NotRequired[Literal['1', '2', '-1', '-2', '0']],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'extended': NotRequired[bool],
    'preview': NotRequired[Literal['0', '1', '2']],
    'preview_length': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkCatalogSectionResponse = ModelVkVkresponseDoc
VkCatalogSectionParams = TypedDict('VkCatalogSectionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'section_id': Required[str],
    'start_from': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkCitiesResponse = ModelVkVkresponseDoc
VkCitiesParams = TypedDict('VkCitiesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'country_id': Required[int],
    'q': NotRequired[str],
    'need_all': NotRequired[bool],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkCitiesByIdResponse = ModelVkVkresponseDoc
VkCitiesByIdParams = TypedDict('VkCitiesByIdParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'city_ids': Required[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkClipsResponse = ModelVkVkresponseDoc
VkClipsParams = TypedDict('VkClipsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'owner_id': Required[int],
    'count': NotRequired[int],
    'start_from': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkCountriesResponse = ModelVkVkresponseDoc
VkCountriesParams = TypedDict('VkCountriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'country_ids': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkGroupAddressesResponse = ModelVkVkresponseDoc
VkGroupAddressesParams = TypedDict('VkGroupAddressesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'group_id': Required[int],
    'address_ids': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkGroupMembersResponse = ModelVkVkresponseDoc
VkGroupMembersParams = TypedDict('VkGroupMembersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'group_id': Required[str],
    'sort': NotRequired[Literal['id_asc', 'id_desc']],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkGroupOnlineStatusResponse = ModelVkVkresponseDoc
VkGroupOnlineStatusParams = TypedDict('VkGroupOnlineStatusParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'group_id': Required[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkGroupsResponse = ModelVkVkresponseDoc
VkGroupsParams = TypedDict('VkGroupsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'group_ids': Required[str],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMarketResponse = ModelVkVkresponseDoc
VkMarketParams = TypedDict('VkMarketParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'owner_id': Required[int],
    'album_id': NotRequired[int],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'extended': NotRequired[bool],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMarketAlbumsResponse = ModelVkVkresponseDoc
VkMarketAlbumsParams = TypedDict('VkMarketAlbumsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'owner_id': Required[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMarketCategoriesResponse = ModelVkVkresponseDoc
VkMarketCategoriesParams = TypedDict('VkMarketCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMarketCommentsResponse = ModelVkVkresponseDoc
VkMarketCommentsParams = TypedDict('VkMarketCommentsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'owner_id': Required[int],
    'item_id': Required[int],
    'need_likes': NotRequired[bool],
    'start_comment_id': NotRequired[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMarketItemsResponse = ModelVkVkresponseDoc
VkMarketItemsParams = TypedDict('VkMarketItemsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'item_ids': Required[str],
    'extended': NotRequired[bool],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicArtistResponse = ModelVkVkresponseDoc
VkMusicArtistParams = TypedDict('VkMusicArtistParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'artist_id': Required[str],
    'tab': NotRequired[Literal['top_audios', 'releases', 'albums', 'singles', 'collections', 'featuring_releases', 'editorial_playlists', 'related', 'pages']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicCatalogResponse = ModelVkVkresponseDoc
VkMusicCatalogParams = TypedDict('VkMusicCatalogParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'section': NotRequired[Literal['curators_genres']],
    'block': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicCuratorResponse = ModelVkVkresponseDoc
VkMusicCuratorParams = TypedDict('VkMusicCuratorParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'curator_id': Required[str],
    'tab': NotRequired[Literal['top_audios', 'playlists']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicPlaylistResponse = ModelVkVkresponseDoc
VkMusicPlaylistParams = TypedDict('VkMusicPlaylistParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'owner_id': Required[int],
    'playlist_id': Required[int],
    'access_key': NotRequired[str],
    'extra_fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicQueueResponse = ModelVkVkresponseDoc
VkMusicQueueParams = TypedDict('VkMusicQueueParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'source': Required[Literal['playlist', 'artist', 'curator', 'similar_track', 'catalog', 'wall']],
    'entity_id': Required[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicTracksResponse = ModelVkVkresponseDoc
VkMusicTracksParams = TypedDict('VkMusicTracksParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'audios': Required[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkPhotosResponse = ModelVkVkresponseDoc
VkPhotosParams = TypedDict('VkPhotosParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'owner_id': Required[int],
    'album_id': Required[str],
    'photo_ids': NotRequired[str],
    'rev': NotRequired[bool],
    'extended': NotRequired[bool],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkPhotosAllResponse = ModelVkVkresponseDoc
VkPhotosAllParams = TypedDict('VkPhotosAllParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'owner_id': Required[int],
    'extended': NotRequired[bool],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'no_service_albums': NotRequired[bool],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkPodcastEpisodesResponse = ModelVkVkresponseDoc
VkPodcastEpisodesParams = TypedDict('VkPodcastEpisodesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'owner_id': Required[int],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkResolveResponse = ModelVkVkresponseDoc
VkResolveParams = TypedDict('VkResolveParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'screen_name': Required[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkSchoolsResponse = ModelVkVkresponseDoc
VkSchoolsParams = TypedDict('VkSchoolsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'city_id': Required[int],
    'q': NotRequired[str],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkStatusResponse = ModelVkVkresponseDoc
VkStatusParams = TypedDict('VkStatusParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'user_id': NotRequired[int],
    'group_id': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUniversitiesResponse = ModelVkVkresponseDoc
VkUniversitiesParams = TypedDict('VkUniversitiesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'city_id': Required[int],
    'q': NotRequired[str],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUserFollowersResponse = ModelVkVkresponseDoc
VkUserFollowersParams = TypedDict('VkUserFollowersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'user_id': Required[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'fields': NotRequired[str],
    'name_case': NotRequired[Literal['nom', 'gen', 'dat', 'acc', 'ins', 'abl']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUserFriendsResponse = ModelVkVkresponseDoc
VkUserFriendsParams = TypedDict('VkUserFriendsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'user_id': Required[int],
    'order': NotRequired[Literal['hints', 'mobile', 'name', 'random', 'smart']],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'fields': NotRequired[str],
    'name_case': NotRequired[Literal['nom', 'gen', 'dat', 'acc', 'ins', 'abl']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUserGiftsResponse = ModelVkVkresponseDoc
VkUserGiftsParams = TypedDict('VkUserGiftsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'user_id': Required[int],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUserGroupsResponse = ModelVkVkresponseDoc
VkUserGroupsParams = TypedDict('VkUserGroupsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'user_id': Required[int],
    'extended': NotRequired[bool],
    'filter': NotRequired[str],
    'fields': NotRequired[str],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUserSubscriptionsResponse = ModelVkVkresponseDoc
VkUserSubscriptionsParams = TypedDict('VkUserSubscriptionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'user_id': Required[int],
    'extended': NotRequired[bool],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUsersResponse = ModelVkVkresponseDoc
VkUsersParams = TypedDict('VkUsersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'user_ids': Required[str],
    'fields': NotRequired[str],
    'name_case': NotRequired[Literal['nom', 'gen', 'dat', 'acc', 'ins', 'abl']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideoAlbumResponse = ModelVkVkresponseDoc
VkVideoAlbumParams = TypedDict('VkVideoAlbumParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'owner_id': Required[int],
    'album_id': Required[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideoAlbumsResponse = ModelVkVkresponseDoc
VkVideoAlbumsParams = TypedDict('VkVideoAlbumsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'owner_id': Required[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'extended': NotRequired[bool],
    'need_system': NotRequired[bool],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideoCatalogResponse = ModelVkVkresponseDoc
VkVideoCatalogParams = TypedDict('VkVideoCatalogParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideoCommentsResponse = ModelVkVkresponseDoc
VkVideoCommentsParams = TypedDict('VkVideoCommentsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'owner_id': Required[int],
    'video_id': Required[int],
    'need_likes': NotRequired[bool],
    'start_comment_id': NotRequired[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc', 'interest']],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'comment_id': NotRequired[int],
    'thread_items_count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideoSearchResponse = ModelVkVkresponseDoc
VkVideoSearchParams = TypedDict('VkVideoSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'sort': NotRequired[Literal['0', '1', '2']],
    'content_type': NotRequired[Literal['all', 'video', 'clip', 'live', 'author']],
    'hd': NotRequired[bool],
    'duration': NotRequired[Literal['any', 'long', 'short']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideosResponse = ModelVkVkresponseDoc
VkVideosParams = TypedDict('VkVideosParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'owner_id': NotRequired[int],
    'videos': NotRequired[str],
    'album_id': NotRequired[int],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'sort_album': NotRequired[Literal['0', '1']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkWallResponse = ModelVkVkresponseDoc
VkWallParams = TypedDict('VkWallParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'owner_id': NotRequired[int],
    'domain': NotRequired[str],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'filter': NotRequired[Literal['owner', 'others', 'all']],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkWallCommentsResponse = ModelVkVkresponseDoc
VkWallCommentsParams = TypedDict('VkWallCommentsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'owner_id': Required[int],
    'post_id': Required[int],
    'need_likes': NotRequired[bool],
    'start_comment_id': NotRequired[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc', 'smart']],
    'preview_length': NotRequired[int],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'comment_id': NotRequired[int],
    'thread_items_count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkWallPostsResponse = ModelVkVkresponseDoc
VkWallPostsParams = TypedDict('VkWallPostsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'posts': Required[str],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkWallSearchResponse = ModelVkVkresponseDoc
VkWallSearchParams = TypedDict('VkWallSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'owner_id': NotRequired[int],
    'domain': NotRequired[str],
    'query': NotRequired[str],
    'owners_only': NotRequired[bool],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

class VkGroup:
    @overload
    def apps(self, **params: Unpack[VkAppsStreamParams]) -> BinaryIO: ...
    @overload
    def apps(self, **params: Unpack[VkAppsTextResponseParams]) -> str: ...
    @overload
    def apps(self, **params: Unpack[VkAppsDefaultParams]) -> VkAppsResponse: ...
    @overload
    def articles(self, **params: Unpack[VkArticlesStreamParams]) -> BinaryIO: ...
    @overload
    def articles(self, **params: Unpack[VkArticlesTextResponseParams]) -> str: ...
    @overload
    def articles(self, **params: Unpack[VkArticlesDefaultParams]) -> VkArticlesResponse: ...
    @overload
    def board_comments(self, **params: Unpack[VkBoardCommentsStreamParams]) -> BinaryIO: ...
    @overload
    def board_comments(self, **params: Unpack[VkBoardCommentsTextResponseParams]) -> str: ...
    @overload
    def board_comments(self, **params: Unpack[VkBoardCommentsDefaultParams]) -> VkBoardCommentsResponse: ...
    @overload
    def board_topics(self, **params: Unpack[VkBoardTopicsStreamParams]) -> BinaryIO: ...
    @overload
    def board_topics(self, **params: Unpack[VkBoardTopicsTextResponseParams]) -> str: ...
    @overload
    def board_topics(self, **params: Unpack[VkBoardTopicsDefaultParams]) -> VkBoardTopicsResponse: ...
    @overload
    def catalog_section(self, **params: Unpack[VkCatalogSectionStreamParams]) -> BinaryIO: ...
    @overload
    def catalog_section(self, **params: Unpack[VkCatalogSectionTextResponseParams]) -> str: ...
    @overload
    def catalog_section(self, **params: Unpack[VkCatalogSectionDefaultParams]) -> VkCatalogSectionResponse: ...
    @overload
    def cities(self, **params: Unpack[VkCitiesStreamParams]) -> BinaryIO: ...
    @overload
    def cities(self, **params: Unpack[VkCitiesTextResponseParams]) -> str: ...
    @overload
    def cities(self, **params: Unpack[VkCitiesDefaultParams]) -> VkCitiesResponse: ...
    @overload
    def cities_by_id(self, **params: Unpack[VkCitiesByIdStreamParams]) -> BinaryIO: ...
    @overload
    def cities_by_id(self, **params: Unpack[VkCitiesByIdTextResponseParams]) -> str: ...
    @overload
    def cities_by_id(self, **params: Unpack[VkCitiesByIdDefaultParams]) -> VkCitiesByIdResponse: ...
    @overload
    def clips(self, **params: Unpack[VkClipsStreamParams]) -> BinaryIO: ...
    @overload
    def clips(self, **params: Unpack[VkClipsTextResponseParams]) -> str: ...
    @overload
    def clips(self, **params: Unpack[VkClipsDefaultParams]) -> VkClipsResponse: ...
    @overload
    def countries(self, **params: Unpack[VkCountriesStreamParams]) -> BinaryIO: ...
    @overload
    def countries(self, **params: Unpack[VkCountriesTextResponseParams]) -> str: ...
    @overload
    def countries(self, **params: Unpack[VkCountriesDefaultParams]) -> VkCountriesResponse: ...
    @overload
    def group_addresses(self, **params: Unpack[VkGroupAddressesStreamParams]) -> BinaryIO: ...
    @overload
    def group_addresses(self, **params: Unpack[VkGroupAddressesTextResponseParams]) -> str: ...
    @overload
    def group_addresses(self, **params: Unpack[VkGroupAddressesDefaultParams]) -> VkGroupAddressesResponse: ...
    @overload
    def group_members(self, **params: Unpack[VkGroupMembersStreamParams]) -> BinaryIO: ...
    @overload
    def group_members(self, **params: Unpack[VkGroupMembersTextResponseParams]) -> str: ...
    @overload
    def group_members(self, **params: Unpack[VkGroupMembersDefaultParams]) -> VkGroupMembersResponse: ...
    @overload
    def group_online_status(self, **params: Unpack[VkGroupOnlineStatusStreamParams]) -> BinaryIO: ...
    @overload
    def group_online_status(self, **params: Unpack[VkGroupOnlineStatusTextResponseParams]) -> str: ...
    @overload
    def group_online_status(self, **params: Unpack[VkGroupOnlineStatusDefaultParams]) -> VkGroupOnlineStatusResponse: ...
    @overload
    def groups(self, **params: Unpack[VkGroupsStreamParams]) -> BinaryIO: ...
    @overload
    def groups(self, **params: Unpack[VkGroupsTextResponseParams]) -> str: ...
    @overload
    def groups(self, **params: Unpack[VkGroupsDefaultParams]) -> VkGroupsResponse: ...
    @overload
    def market(self, **params: Unpack[VkMarketStreamParams]) -> BinaryIO: ...
    @overload
    def market(self, **params: Unpack[VkMarketTextResponseParams]) -> str: ...
    @overload
    def market(self, **params: Unpack[VkMarketDefaultParams]) -> VkMarketResponse: ...
    @overload
    def market_albums(self, **params: Unpack[VkMarketAlbumsStreamParams]) -> BinaryIO: ...
    @overload
    def market_albums(self, **params: Unpack[VkMarketAlbumsTextResponseParams]) -> str: ...
    @overload
    def market_albums(self, **params: Unpack[VkMarketAlbumsDefaultParams]) -> VkMarketAlbumsResponse: ...
    @overload
    def market_categories(self, **params: Unpack[VkMarketCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def market_categories(self, **params: Unpack[VkMarketCategoriesTextResponseParams]) -> str: ...
    @overload
    def market_categories(self, **params: Unpack[VkMarketCategoriesDefaultParams]) -> VkMarketCategoriesResponse: ...
    @overload
    def market_comments(self, **params: Unpack[VkMarketCommentsStreamParams]) -> BinaryIO: ...
    @overload
    def market_comments(self, **params: Unpack[VkMarketCommentsTextResponseParams]) -> str: ...
    @overload
    def market_comments(self, **params: Unpack[VkMarketCommentsDefaultParams]) -> VkMarketCommentsResponse: ...
    @overload
    def market_items(self, **params: Unpack[VkMarketItemsStreamParams]) -> BinaryIO: ...
    @overload
    def market_items(self, **params: Unpack[VkMarketItemsTextResponseParams]) -> str: ...
    @overload
    def market_items(self, **params: Unpack[VkMarketItemsDefaultParams]) -> VkMarketItemsResponse: ...
    @overload
    def music_artist(self, **params: Unpack[VkMusicArtistStreamParams]) -> BinaryIO: ...
    @overload
    def music_artist(self, **params: Unpack[VkMusicArtistTextResponseParams]) -> str: ...
    @overload
    def music_artist(self, **params: Unpack[VkMusicArtistDefaultParams]) -> VkMusicArtistResponse: ...
    @overload
    def music_catalog(self, **params: Unpack[VkMusicCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def music_catalog(self, **params: Unpack[VkMusicCatalogTextResponseParams]) -> str: ...
    @overload
    def music_catalog(self, **params: Unpack[VkMusicCatalogDefaultParams]) -> VkMusicCatalogResponse: ...
    @overload
    def music_curator(self, **params: Unpack[VkMusicCuratorStreamParams]) -> BinaryIO: ...
    @overload
    def music_curator(self, **params: Unpack[VkMusicCuratorTextResponseParams]) -> str: ...
    @overload
    def music_curator(self, **params: Unpack[VkMusicCuratorDefaultParams]) -> VkMusicCuratorResponse: ...
    @overload
    def music_playlist(self, **params: Unpack[VkMusicPlaylistStreamParams]) -> BinaryIO: ...
    @overload
    def music_playlist(self, **params: Unpack[VkMusicPlaylistTextResponseParams]) -> str: ...
    @overload
    def music_playlist(self, **params: Unpack[VkMusicPlaylistDefaultParams]) -> VkMusicPlaylistResponse: ...
    @overload
    def music_queue(self, **params: Unpack[VkMusicQueueStreamParams]) -> BinaryIO: ...
    @overload
    def music_queue(self, **params: Unpack[VkMusicQueueTextResponseParams]) -> str: ...
    @overload
    def music_queue(self, **params: Unpack[VkMusicQueueDefaultParams]) -> VkMusicQueueResponse: ...
    @overload
    def music_tracks(self, **params: Unpack[VkMusicTracksStreamParams]) -> BinaryIO: ...
    @overload
    def music_tracks(self, **params: Unpack[VkMusicTracksTextResponseParams]) -> str: ...
    @overload
    def music_tracks(self, **params: Unpack[VkMusicTracksDefaultParams]) -> VkMusicTracksResponse: ...
    @overload
    def photos(self, **params: Unpack[VkPhotosStreamParams]) -> BinaryIO: ...
    @overload
    def photos(self, **params: Unpack[VkPhotosTextResponseParams]) -> str: ...
    @overload
    def photos(self, **params: Unpack[VkPhotosDefaultParams]) -> VkPhotosResponse: ...
    @overload
    def photos_all(self, **params: Unpack[VkPhotosAllStreamParams]) -> BinaryIO: ...
    @overload
    def photos_all(self, **params: Unpack[VkPhotosAllTextResponseParams]) -> str: ...
    @overload
    def photos_all(self, **params: Unpack[VkPhotosAllDefaultParams]) -> VkPhotosAllResponse: ...
    @overload
    def podcast_episodes(self, **params: Unpack[VkPodcastEpisodesStreamParams]) -> BinaryIO: ...
    @overload
    def podcast_episodes(self, **params: Unpack[VkPodcastEpisodesTextResponseParams]) -> str: ...
    @overload
    def podcast_episodes(self, **params: Unpack[VkPodcastEpisodesDefaultParams]) -> VkPodcastEpisodesResponse: ...
    @overload
    def resolve(self, **params: Unpack[VkResolveStreamParams]) -> BinaryIO: ...
    @overload
    def resolve(self, **params: Unpack[VkResolveTextResponseParams]) -> str: ...
    @overload
    def resolve(self, **params: Unpack[VkResolveDefaultParams]) -> VkResolveResponse: ...
    @overload
    def schools(self, **params: Unpack[VkSchoolsStreamParams]) -> BinaryIO: ...
    @overload
    def schools(self, **params: Unpack[VkSchoolsTextResponseParams]) -> str: ...
    @overload
    def schools(self, **params: Unpack[VkSchoolsDefaultParams]) -> VkSchoolsResponse: ...
    @overload
    def status(self, **params: Unpack[VkStatusStreamParams]) -> BinaryIO: ...
    @overload
    def status(self, **params: Unpack[VkStatusTextResponseParams]) -> str: ...
    @overload
    def status(self, **params: Unpack[VkStatusDefaultParams]) -> VkStatusResponse: ...
    @overload
    def universities(self, **params: Unpack[VkUniversitiesStreamParams]) -> BinaryIO: ...
    @overload
    def universities(self, **params: Unpack[VkUniversitiesTextResponseParams]) -> str: ...
    @overload
    def universities(self, **params: Unpack[VkUniversitiesDefaultParams]) -> VkUniversitiesResponse: ...
    @overload
    def user_followers(self, **params: Unpack[VkUserFollowersStreamParams]) -> BinaryIO: ...
    @overload
    def user_followers(self, **params: Unpack[VkUserFollowersTextResponseParams]) -> str: ...
    @overload
    def user_followers(self, **params: Unpack[VkUserFollowersDefaultParams]) -> VkUserFollowersResponse: ...
    @overload
    def user_friends(self, **params: Unpack[VkUserFriendsStreamParams]) -> BinaryIO: ...
    @overload
    def user_friends(self, **params: Unpack[VkUserFriendsTextResponseParams]) -> str: ...
    @overload
    def user_friends(self, **params: Unpack[VkUserFriendsDefaultParams]) -> VkUserFriendsResponse: ...
    @overload
    def user_gifts(self, **params: Unpack[VkUserGiftsStreamParams]) -> BinaryIO: ...
    @overload
    def user_gifts(self, **params: Unpack[VkUserGiftsTextResponseParams]) -> str: ...
    @overload
    def user_gifts(self, **params: Unpack[VkUserGiftsDefaultParams]) -> VkUserGiftsResponse: ...
    @overload
    def user_groups(self, **params: Unpack[VkUserGroupsStreamParams]) -> BinaryIO: ...
    @overload
    def user_groups(self, **params: Unpack[VkUserGroupsTextResponseParams]) -> str: ...
    @overload
    def user_groups(self, **params: Unpack[VkUserGroupsDefaultParams]) -> VkUserGroupsResponse: ...
    @overload
    def user_subscriptions(self, **params: Unpack[VkUserSubscriptionsStreamParams]) -> BinaryIO: ...
    @overload
    def user_subscriptions(self, **params: Unpack[VkUserSubscriptionsTextResponseParams]) -> str: ...
    @overload
    def user_subscriptions(self, **params: Unpack[VkUserSubscriptionsDefaultParams]) -> VkUserSubscriptionsResponse: ...
    @overload
    def users(self, **params: Unpack[VkUsersStreamParams]) -> BinaryIO: ...
    @overload
    def users(self, **params: Unpack[VkUsersTextResponseParams]) -> str: ...
    @overload
    def users(self, **params: Unpack[VkUsersDefaultParams]) -> VkUsersResponse: ...
    @overload
    def video_album(self, **params: Unpack[VkVideoAlbumStreamParams]) -> BinaryIO: ...
    @overload
    def video_album(self, **params: Unpack[VkVideoAlbumTextResponseParams]) -> str: ...
    @overload
    def video_album(self, **params: Unpack[VkVideoAlbumDefaultParams]) -> VkVideoAlbumResponse: ...
    @overload
    def video_albums(self, **params: Unpack[VkVideoAlbumsStreamParams]) -> BinaryIO: ...
    @overload
    def video_albums(self, **params: Unpack[VkVideoAlbumsTextResponseParams]) -> str: ...
    @overload
    def video_albums(self, **params: Unpack[VkVideoAlbumsDefaultParams]) -> VkVideoAlbumsResponse: ...
    @overload
    def video_catalog(self, **params: Unpack[VkVideoCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def video_catalog(self, **params: Unpack[VkVideoCatalogTextResponseParams]) -> str: ...
    @overload
    def video_catalog(self, **params: Unpack[VkVideoCatalogDefaultParams]) -> VkVideoCatalogResponse: ...
    @overload
    def video_comments(self, **params: Unpack[VkVideoCommentsStreamParams]) -> BinaryIO: ...
    @overload
    def video_comments(self, **params: Unpack[VkVideoCommentsTextResponseParams]) -> str: ...
    @overload
    def video_comments(self, **params: Unpack[VkVideoCommentsDefaultParams]) -> VkVideoCommentsResponse: ...
    @overload
    def video_search(self, **params: Unpack[VkVideoSearchStreamParams]) -> BinaryIO: ...
    @overload
    def video_search(self, **params: Unpack[VkVideoSearchTextResponseParams]) -> str: ...
    @overload
    def video_search(self, **params: Unpack[VkVideoSearchDefaultParams]) -> VkVideoSearchResponse: ...
    @overload
    def videos(self, **params: Unpack[VkVideosStreamParams]) -> BinaryIO: ...
    @overload
    def videos(self, **params: Unpack[VkVideosTextResponseParams]) -> str: ...
    @overload
    def videos(self, **params: Unpack[VkVideosDefaultParams]) -> VkVideosResponse: ...
    @overload
    def wall(self, **params: Unpack[VkWallStreamParams]) -> BinaryIO: ...
    @overload
    def wall(self, **params: Unpack[VkWallTextResponseParams]) -> str: ...
    @overload
    def wall(self, **params: Unpack[VkWallDefaultParams]) -> VkWallResponse: ...
    @overload
    def wall_comments(self, **params: Unpack[VkWallCommentsStreamParams]) -> BinaryIO: ...
    @overload
    def wall_comments(self, **params: Unpack[VkWallCommentsTextResponseParams]) -> str: ...
    @overload
    def wall_comments(self, **params: Unpack[VkWallCommentsDefaultParams]) -> VkWallCommentsResponse: ...
    @overload
    def wall_posts(self, **params: Unpack[VkWallPostsStreamParams]) -> BinaryIO: ...
    @overload
    def wall_posts(self, **params: Unpack[VkWallPostsTextResponseParams]) -> str: ...
    @overload
    def wall_posts(self, **params: Unpack[VkWallPostsDefaultParams]) -> VkWallPostsResponse: ...
    @overload
    def wall_search(self, **params: Unpack[VkWallSearchStreamParams]) -> BinaryIO: ...
    @overload
    def wall_search(self, **params: Unpack[VkWallSearchTextResponseParams]) -> str: ...
    @overload
    def wall_search(self, **params: Unpack[VkWallSearchDefaultParams]) -> VkWallSearchResponse: ...

OperationId = Literal[
    'vk-apps',
    'vk-articles',
    'vk-board-comments',
    'vk-board-topics',
    'vk-catalog-section',
    'vk-cities',
    'vk-cities-by-id',
    'vk-clips',
    'vk-countries',
    'vk-group-addresses',
    'vk-group-members',
    'vk-group-online-status',
    'vk-groups',
    'vk-market',
    'vk-market-albums',
    'vk-market-categories',
    'vk-market-comments',
    'vk-market-items',
    'vk-music-artist',
    'vk-music-catalog',
    'vk-music-curator',
    'vk-music-playlist',
    'vk-music-queue',
    'vk-music-tracks',
    'vk-photos',
    'vk-photos-all',
    'vk-podcast-episodes',
    'vk-resolve',
    'vk-schools',
    'vk-status',
    'vk-universities',
    'vk-user-followers',
    'vk-user-friends',
    'vk-user-gifts',
    'vk-user-groups',
    'vk-user-subscriptions',
    'vk-users',
    'vk-video-album',
    'vk-video-albums',
    'vk-video-catalog',
    'vk-video-comments',
    'vk-video-search',
    'vk-videos',
    'vk-wall',
    'vk-wall-comments',
    'vk-wall-posts',
    'vk-wall-search',
]

class CrawloraClient:
    vk: VkGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-apps'],
        params: VkAppsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkAppsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-articles'],
        params: VkArticlesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkArticlesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-board-comments'],
        params: VkBoardCommentsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkBoardCommentsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-board-topics'],
        params: VkBoardTopicsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkBoardTopicsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-catalog-section'],
        params: VkCatalogSectionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkCatalogSectionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-cities'],
        params: VkCitiesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkCitiesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-cities-by-id'],
        params: VkCitiesByIdParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkCitiesByIdResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-clips'],
        params: VkClipsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkClipsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-countries'],
        params: VkCountriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkCountriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-group-addresses'],
        params: VkGroupAddressesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkGroupAddressesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-group-members'],
        params: VkGroupMembersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkGroupMembersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-group-online-status'],
        params: VkGroupOnlineStatusParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkGroupOnlineStatusResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-groups'],
        params: VkGroupsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkGroupsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-market'],
        params: VkMarketParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkMarketResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-market-albums'],
        params: VkMarketAlbumsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkMarketAlbumsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-market-categories'],
        params: VkMarketCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkMarketCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-market-comments'],
        params: VkMarketCommentsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkMarketCommentsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-market-items'],
        params: VkMarketItemsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkMarketItemsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-music-artist'],
        params: VkMusicArtistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkMusicArtistResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-music-catalog'],
        params: VkMusicCatalogParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkMusicCatalogResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-music-curator'],
        params: VkMusicCuratorParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkMusicCuratorResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-music-playlist'],
        params: VkMusicPlaylistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkMusicPlaylistResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-music-queue'],
        params: VkMusicQueueParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkMusicQueueResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-music-tracks'],
        params: VkMusicTracksParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkMusicTracksResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-photos'],
        params: VkPhotosParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkPhotosResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-photos-all'],
        params: VkPhotosAllParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkPhotosAllResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-podcast-episodes'],
        params: VkPodcastEpisodesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkPodcastEpisodesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-resolve'],
        params: VkResolveParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkResolveResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-schools'],
        params: VkSchoolsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkSchoolsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-status'],
        params: VkStatusParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkStatusResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-universities'],
        params: VkUniversitiesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkUniversitiesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-user-followers'],
        params: VkUserFollowersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkUserFollowersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-user-friends'],
        params: VkUserFriendsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkUserFriendsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-user-gifts'],
        params: VkUserGiftsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkUserGiftsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-user-groups'],
        params: VkUserGroupsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkUserGroupsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-user-subscriptions'],
        params: VkUserSubscriptionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkUserSubscriptionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-users'],
        params: VkUsersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkUsersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-video-album'],
        params: VkVideoAlbumParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkVideoAlbumResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-video-albums'],
        params: VkVideoAlbumsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkVideoAlbumsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-video-catalog'],
        params: VkVideoCatalogParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkVideoCatalogResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-video-comments'],
        params: VkVideoCommentsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkVideoCommentsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-video-search'],
        params: VkVideoSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkVideoSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-videos'],
        params: VkVideosParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkVideosResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-wall'],
        params: VkWallParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkWallResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-wall-comments'],
        params: VkWallCommentsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkWallCommentsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-wall-posts'],
        params: VkWallPostsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkWallPostsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['vk-wall-search'],
        params: VkWallSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkWallSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-apps'],
        params: VkAppsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkAppsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-articles'],
        params: VkArticlesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkArticlesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-board-comments'],
        params: VkBoardCommentsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkBoardCommentsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-board-topics'],
        params: VkBoardTopicsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkBoardTopicsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-catalog-section'],
        params: VkCatalogSectionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkCatalogSectionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-cities'],
        params: VkCitiesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkCitiesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-cities-by-id'],
        params: VkCitiesByIdParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkCitiesByIdResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-clips'],
        params: VkClipsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkClipsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-countries'],
        params: VkCountriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkCountriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-group-addresses'],
        params: VkGroupAddressesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkGroupAddressesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-group-members'],
        params: VkGroupMembersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkGroupMembersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-group-online-status'],
        params: VkGroupOnlineStatusParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkGroupOnlineStatusResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-groups'],
        params: VkGroupsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkGroupsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-market'],
        params: VkMarketParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkMarketResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-market-albums'],
        params: VkMarketAlbumsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkMarketAlbumsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-market-categories'],
        params: VkMarketCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkMarketCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-market-comments'],
        params: VkMarketCommentsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkMarketCommentsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-market-items'],
        params: VkMarketItemsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkMarketItemsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-music-artist'],
        params: VkMusicArtistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkMusicArtistResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-music-catalog'],
        params: VkMusicCatalogParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkMusicCatalogResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-music-curator'],
        params: VkMusicCuratorParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkMusicCuratorResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-music-playlist'],
        params: VkMusicPlaylistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkMusicPlaylistResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-music-queue'],
        params: VkMusicQueueParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkMusicQueueResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-music-tracks'],
        params: VkMusicTracksParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkMusicTracksResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-photos'],
        params: VkPhotosParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkPhotosResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-photos-all'],
        params: VkPhotosAllParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkPhotosAllResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-podcast-episodes'],
        params: VkPodcastEpisodesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkPodcastEpisodesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-resolve'],
        params: VkResolveParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkResolveResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-schools'],
        params: VkSchoolsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkSchoolsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-status'],
        params: VkStatusParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkStatusResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-universities'],
        params: VkUniversitiesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkUniversitiesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-user-followers'],
        params: VkUserFollowersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkUserFollowersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-user-friends'],
        params: VkUserFriendsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkUserFriendsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-user-gifts'],
        params: VkUserGiftsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkUserGiftsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-user-groups'],
        params: VkUserGroupsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkUserGroupsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-user-subscriptions'],
        params: VkUserSubscriptionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkUserSubscriptionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-users'],
        params: VkUsersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkUsersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-video-album'],
        params: VkVideoAlbumParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkVideoAlbumResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-video-albums'],
        params: VkVideoAlbumsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkVideoAlbumsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-video-catalog'],
        params: VkVideoCatalogParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkVideoCatalogResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-video-comments'],
        params: VkVideoCommentsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkVideoCommentsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-video-search'],
        params: VkVideoSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkVideoSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-videos'],
        params: VkVideosParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkVideosResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-wall'],
        params: VkWallParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkWallResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-wall-comments'],
        params: VkWallCommentsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkWallCommentsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-wall-posts'],
        params: VkWallPostsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkWallPostsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['vk-wall-search'],
        params: VkWallSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> VkWallSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class VKClient(CrawloraClient):
    def __enter__(self) -> VKClient: ...
    @overload
    def apps(self, **params: Unpack[VkAppsStreamParams]) -> BinaryIO: ...
    @overload
    def apps(self, **params: Unpack[VkAppsTextResponseParams]) -> str: ...
    @overload
    def apps(self, **params: Unpack[VkAppsDefaultParams]) -> VkAppsResponse: ...
    @overload
    def articles(self, **params: Unpack[VkArticlesStreamParams]) -> BinaryIO: ...
    @overload
    def articles(self, **params: Unpack[VkArticlesTextResponseParams]) -> str: ...
    @overload
    def articles(self, **params: Unpack[VkArticlesDefaultParams]) -> VkArticlesResponse: ...
    @overload
    def board_comments(self, **params: Unpack[VkBoardCommentsStreamParams]) -> BinaryIO: ...
    @overload
    def board_comments(self, **params: Unpack[VkBoardCommentsTextResponseParams]) -> str: ...
    @overload
    def board_comments(self, **params: Unpack[VkBoardCommentsDefaultParams]) -> VkBoardCommentsResponse: ...
    @overload
    def board_topics(self, **params: Unpack[VkBoardTopicsStreamParams]) -> BinaryIO: ...
    @overload
    def board_topics(self, **params: Unpack[VkBoardTopicsTextResponseParams]) -> str: ...
    @overload
    def board_topics(self, **params: Unpack[VkBoardTopicsDefaultParams]) -> VkBoardTopicsResponse: ...
    @overload
    def catalog_section(self, **params: Unpack[VkCatalogSectionStreamParams]) -> BinaryIO: ...
    @overload
    def catalog_section(self, **params: Unpack[VkCatalogSectionTextResponseParams]) -> str: ...
    @overload
    def catalog_section(self, **params: Unpack[VkCatalogSectionDefaultParams]) -> VkCatalogSectionResponse: ...
    @overload
    def cities(self, **params: Unpack[VkCitiesStreamParams]) -> BinaryIO: ...
    @overload
    def cities(self, **params: Unpack[VkCitiesTextResponseParams]) -> str: ...
    @overload
    def cities(self, **params: Unpack[VkCitiesDefaultParams]) -> VkCitiesResponse: ...
    @overload
    def cities_by_id(self, **params: Unpack[VkCitiesByIdStreamParams]) -> BinaryIO: ...
    @overload
    def cities_by_id(self, **params: Unpack[VkCitiesByIdTextResponseParams]) -> str: ...
    @overload
    def cities_by_id(self, **params: Unpack[VkCitiesByIdDefaultParams]) -> VkCitiesByIdResponse: ...
    @overload
    def clips(self, **params: Unpack[VkClipsStreamParams]) -> BinaryIO: ...
    @overload
    def clips(self, **params: Unpack[VkClipsTextResponseParams]) -> str: ...
    @overload
    def clips(self, **params: Unpack[VkClipsDefaultParams]) -> VkClipsResponse: ...
    @overload
    def countries(self, **params: Unpack[VkCountriesStreamParams]) -> BinaryIO: ...
    @overload
    def countries(self, **params: Unpack[VkCountriesTextResponseParams]) -> str: ...
    @overload
    def countries(self, **params: Unpack[VkCountriesDefaultParams]) -> VkCountriesResponse: ...
    @overload
    def group_addresses(self, **params: Unpack[VkGroupAddressesStreamParams]) -> BinaryIO: ...
    @overload
    def group_addresses(self, **params: Unpack[VkGroupAddressesTextResponseParams]) -> str: ...
    @overload
    def group_addresses(self, **params: Unpack[VkGroupAddressesDefaultParams]) -> VkGroupAddressesResponse: ...
    @overload
    def group_members(self, **params: Unpack[VkGroupMembersStreamParams]) -> BinaryIO: ...
    @overload
    def group_members(self, **params: Unpack[VkGroupMembersTextResponseParams]) -> str: ...
    @overload
    def group_members(self, **params: Unpack[VkGroupMembersDefaultParams]) -> VkGroupMembersResponse: ...
    @overload
    def group_online_status(self, **params: Unpack[VkGroupOnlineStatusStreamParams]) -> BinaryIO: ...
    @overload
    def group_online_status(self, **params: Unpack[VkGroupOnlineStatusTextResponseParams]) -> str: ...
    @overload
    def group_online_status(self, **params: Unpack[VkGroupOnlineStatusDefaultParams]) -> VkGroupOnlineStatusResponse: ...
    @overload
    def groups(self, **params: Unpack[VkGroupsStreamParams]) -> BinaryIO: ...
    @overload
    def groups(self, **params: Unpack[VkGroupsTextResponseParams]) -> str: ...
    @overload
    def groups(self, **params: Unpack[VkGroupsDefaultParams]) -> VkGroupsResponse: ...
    @overload
    def market(self, **params: Unpack[VkMarketStreamParams]) -> BinaryIO: ...
    @overload
    def market(self, **params: Unpack[VkMarketTextResponseParams]) -> str: ...
    @overload
    def market(self, **params: Unpack[VkMarketDefaultParams]) -> VkMarketResponse: ...
    @overload
    def market_albums(self, **params: Unpack[VkMarketAlbumsStreamParams]) -> BinaryIO: ...
    @overload
    def market_albums(self, **params: Unpack[VkMarketAlbumsTextResponseParams]) -> str: ...
    @overload
    def market_albums(self, **params: Unpack[VkMarketAlbumsDefaultParams]) -> VkMarketAlbumsResponse: ...
    @overload
    def market_categories(self, **params: Unpack[VkMarketCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def market_categories(self, **params: Unpack[VkMarketCategoriesTextResponseParams]) -> str: ...
    @overload
    def market_categories(self, **params: Unpack[VkMarketCategoriesDefaultParams]) -> VkMarketCategoriesResponse: ...
    @overload
    def market_comments(self, **params: Unpack[VkMarketCommentsStreamParams]) -> BinaryIO: ...
    @overload
    def market_comments(self, **params: Unpack[VkMarketCommentsTextResponseParams]) -> str: ...
    @overload
    def market_comments(self, **params: Unpack[VkMarketCommentsDefaultParams]) -> VkMarketCommentsResponse: ...
    @overload
    def market_items(self, **params: Unpack[VkMarketItemsStreamParams]) -> BinaryIO: ...
    @overload
    def market_items(self, **params: Unpack[VkMarketItemsTextResponseParams]) -> str: ...
    @overload
    def market_items(self, **params: Unpack[VkMarketItemsDefaultParams]) -> VkMarketItemsResponse: ...
    @overload
    def music_artist(self, **params: Unpack[VkMusicArtistStreamParams]) -> BinaryIO: ...
    @overload
    def music_artist(self, **params: Unpack[VkMusicArtistTextResponseParams]) -> str: ...
    @overload
    def music_artist(self, **params: Unpack[VkMusicArtistDefaultParams]) -> VkMusicArtistResponse: ...
    @overload
    def music_catalog(self, **params: Unpack[VkMusicCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def music_catalog(self, **params: Unpack[VkMusicCatalogTextResponseParams]) -> str: ...
    @overload
    def music_catalog(self, **params: Unpack[VkMusicCatalogDefaultParams]) -> VkMusicCatalogResponse: ...
    @overload
    def music_curator(self, **params: Unpack[VkMusicCuratorStreamParams]) -> BinaryIO: ...
    @overload
    def music_curator(self, **params: Unpack[VkMusicCuratorTextResponseParams]) -> str: ...
    @overload
    def music_curator(self, **params: Unpack[VkMusicCuratorDefaultParams]) -> VkMusicCuratorResponse: ...
    @overload
    def music_playlist(self, **params: Unpack[VkMusicPlaylistStreamParams]) -> BinaryIO: ...
    @overload
    def music_playlist(self, **params: Unpack[VkMusicPlaylistTextResponseParams]) -> str: ...
    @overload
    def music_playlist(self, **params: Unpack[VkMusicPlaylistDefaultParams]) -> VkMusicPlaylistResponse: ...
    @overload
    def music_queue(self, **params: Unpack[VkMusicQueueStreamParams]) -> BinaryIO: ...
    @overload
    def music_queue(self, **params: Unpack[VkMusicQueueTextResponseParams]) -> str: ...
    @overload
    def music_queue(self, **params: Unpack[VkMusicQueueDefaultParams]) -> VkMusicQueueResponse: ...
    @overload
    def music_tracks(self, **params: Unpack[VkMusicTracksStreamParams]) -> BinaryIO: ...
    @overload
    def music_tracks(self, **params: Unpack[VkMusicTracksTextResponseParams]) -> str: ...
    @overload
    def music_tracks(self, **params: Unpack[VkMusicTracksDefaultParams]) -> VkMusicTracksResponse: ...
    @overload
    def photos(self, **params: Unpack[VkPhotosStreamParams]) -> BinaryIO: ...
    @overload
    def photos(self, **params: Unpack[VkPhotosTextResponseParams]) -> str: ...
    @overload
    def photos(self, **params: Unpack[VkPhotosDefaultParams]) -> VkPhotosResponse: ...
    @overload
    def photos_all(self, **params: Unpack[VkPhotosAllStreamParams]) -> BinaryIO: ...
    @overload
    def photos_all(self, **params: Unpack[VkPhotosAllTextResponseParams]) -> str: ...
    @overload
    def photos_all(self, **params: Unpack[VkPhotosAllDefaultParams]) -> VkPhotosAllResponse: ...
    @overload
    def podcast_episodes(self, **params: Unpack[VkPodcastEpisodesStreamParams]) -> BinaryIO: ...
    @overload
    def podcast_episodes(self, **params: Unpack[VkPodcastEpisodesTextResponseParams]) -> str: ...
    @overload
    def podcast_episodes(self, **params: Unpack[VkPodcastEpisodesDefaultParams]) -> VkPodcastEpisodesResponse: ...
    @overload
    def resolve(self, **params: Unpack[VkResolveStreamParams]) -> BinaryIO: ...
    @overload
    def resolve(self, **params: Unpack[VkResolveTextResponseParams]) -> str: ...
    @overload
    def resolve(self, **params: Unpack[VkResolveDefaultParams]) -> VkResolveResponse: ...
    @overload
    def schools(self, **params: Unpack[VkSchoolsStreamParams]) -> BinaryIO: ...
    @overload
    def schools(self, **params: Unpack[VkSchoolsTextResponseParams]) -> str: ...
    @overload
    def schools(self, **params: Unpack[VkSchoolsDefaultParams]) -> VkSchoolsResponse: ...
    @overload
    def status(self, **params: Unpack[VkStatusStreamParams]) -> BinaryIO: ...
    @overload
    def status(self, **params: Unpack[VkStatusTextResponseParams]) -> str: ...
    @overload
    def status(self, **params: Unpack[VkStatusDefaultParams]) -> VkStatusResponse: ...
    @overload
    def universities(self, **params: Unpack[VkUniversitiesStreamParams]) -> BinaryIO: ...
    @overload
    def universities(self, **params: Unpack[VkUniversitiesTextResponseParams]) -> str: ...
    @overload
    def universities(self, **params: Unpack[VkUniversitiesDefaultParams]) -> VkUniversitiesResponse: ...
    @overload
    def user_followers(self, **params: Unpack[VkUserFollowersStreamParams]) -> BinaryIO: ...
    @overload
    def user_followers(self, **params: Unpack[VkUserFollowersTextResponseParams]) -> str: ...
    @overload
    def user_followers(self, **params: Unpack[VkUserFollowersDefaultParams]) -> VkUserFollowersResponse: ...
    @overload
    def user_friends(self, **params: Unpack[VkUserFriendsStreamParams]) -> BinaryIO: ...
    @overload
    def user_friends(self, **params: Unpack[VkUserFriendsTextResponseParams]) -> str: ...
    @overload
    def user_friends(self, **params: Unpack[VkUserFriendsDefaultParams]) -> VkUserFriendsResponse: ...
    @overload
    def user_gifts(self, **params: Unpack[VkUserGiftsStreamParams]) -> BinaryIO: ...
    @overload
    def user_gifts(self, **params: Unpack[VkUserGiftsTextResponseParams]) -> str: ...
    @overload
    def user_gifts(self, **params: Unpack[VkUserGiftsDefaultParams]) -> VkUserGiftsResponse: ...
    @overload
    def user_groups(self, **params: Unpack[VkUserGroupsStreamParams]) -> BinaryIO: ...
    @overload
    def user_groups(self, **params: Unpack[VkUserGroupsTextResponseParams]) -> str: ...
    @overload
    def user_groups(self, **params: Unpack[VkUserGroupsDefaultParams]) -> VkUserGroupsResponse: ...
    @overload
    def user_subscriptions(self, **params: Unpack[VkUserSubscriptionsStreamParams]) -> BinaryIO: ...
    @overload
    def user_subscriptions(self, **params: Unpack[VkUserSubscriptionsTextResponseParams]) -> str: ...
    @overload
    def user_subscriptions(self, **params: Unpack[VkUserSubscriptionsDefaultParams]) -> VkUserSubscriptionsResponse: ...
    @overload
    def users(self, **params: Unpack[VkUsersStreamParams]) -> BinaryIO: ...
    @overload
    def users(self, **params: Unpack[VkUsersTextResponseParams]) -> str: ...
    @overload
    def users(self, **params: Unpack[VkUsersDefaultParams]) -> VkUsersResponse: ...
    @overload
    def video_album(self, **params: Unpack[VkVideoAlbumStreamParams]) -> BinaryIO: ...
    @overload
    def video_album(self, **params: Unpack[VkVideoAlbumTextResponseParams]) -> str: ...
    @overload
    def video_album(self, **params: Unpack[VkVideoAlbumDefaultParams]) -> VkVideoAlbumResponse: ...
    @overload
    def video_albums(self, **params: Unpack[VkVideoAlbumsStreamParams]) -> BinaryIO: ...
    @overload
    def video_albums(self, **params: Unpack[VkVideoAlbumsTextResponseParams]) -> str: ...
    @overload
    def video_albums(self, **params: Unpack[VkVideoAlbumsDefaultParams]) -> VkVideoAlbumsResponse: ...
    @overload
    def video_catalog(self, **params: Unpack[VkVideoCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def video_catalog(self, **params: Unpack[VkVideoCatalogTextResponseParams]) -> str: ...
    @overload
    def video_catalog(self, **params: Unpack[VkVideoCatalogDefaultParams]) -> VkVideoCatalogResponse: ...
    @overload
    def video_comments(self, **params: Unpack[VkVideoCommentsStreamParams]) -> BinaryIO: ...
    @overload
    def video_comments(self, **params: Unpack[VkVideoCommentsTextResponseParams]) -> str: ...
    @overload
    def video_comments(self, **params: Unpack[VkVideoCommentsDefaultParams]) -> VkVideoCommentsResponse: ...
    @overload
    def video_search(self, **params: Unpack[VkVideoSearchStreamParams]) -> BinaryIO: ...
    @overload
    def video_search(self, **params: Unpack[VkVideoSearchTextResponseParams]) -> str: ...
    @overload
    def video_search(self, **params: Unpack[VkVideoSearchDefaultParams]) -> VkVideoSearchResponse: ...
    @overload
    def videos(self, **params: Unpack[VkVideosStreamParams]) -> BinaryIO: ...
    @overload
    def videos(self, **params: Unpack[VkVideosTextResponseParams]) -> str: ...
    @overload
    def videos(self, **params: Unpack[VkVideosDefaultParams]) -> VkVideosResponse: ...
    @overload
    def wall(self, **params: Unpack[VkWallStreamParams]) -> BinaryIO: ...
    @overload
    def wall(self, **params: Unpack[VkWallTextResponseParams]) -> str: ...
    @overload
    def wall(self, **params: Unpack[VkWallDefaultParams]) -> VkWallResponse: ...
    @overload
    def wall_comments(self, **params: Unpack[VkWallCommentsStreamParams]) -> BinaryIO: ...
    @overload
    def wall_comments(self, **params: Unpack[VkWallCommentsTextResponseParams]) -> str: ...
    @overload
    def wall_comments(self, **params: Unpack[VkWallCommentsDefaultParams]) -> VkWallCommentsResponse: ...
    @overload
    def wall_posts(self, **params: Unpack[VkWallPostsStreamParams]) -> BinaryIO: ...
    @overload
    def wall_posts(self, **params: Unpack[VkWallPostsTextResponseParams]) -> str: ...
    @overload
    def wall_posts(self, **params: Unpack[VkWallPostsDefaultParams]) -> VkWallPostsResponse: ...
    @overload
    def wall_search(self, **params: Unpack[VkWallSearchStreamParams]) -> BinaryIO: ...
    @overload
    def wall_search(self, **params: Unpack[VkWallSearchTextResponseParams]) -> str: ...
    @overload
    def wall_search(self, **params: Unpack[VkWallSearchDefaultParams]) -> VkWallSearchResponse: ...

class AsyncVKClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncVKClient: ...
    vk: _AsyncVkGroup
    @overload
    async def apps(self, **params: Unpack[VkAppsStreamParams]) -> BinaryIO: ...
    @overload
    async def apps(self, **params: Unpack[VkAppsTextResponseParams]) -> str: ...
    @overload
    async def apps(self, **params: Unpack[VkAppsDefaultParams]) -> VkAppsResponse: ...
    @overload
    async def articles(self, **params: Unpack[VkArticlesStreamParams]) -> BinaryIO: ...
    @overload
    async def articles(self, **params: Unpack[VkArticlesTextResponseParams]) -> str: ...
    @overload
    async def articles(self, **params: Unpack[VkArticlesDefaultParams]) -> VkArticlesResponse: ...
    @overload
    async def board_comments(self, **params: Unpack[VkBoardCommentsStreamParams]) -> BinaryIO: ...
    @overload
    async def board_comments(self, **params: Unpack[VkBoardCommentsTextResponseParams]) -> str: ...
    @overload
    async def board_comments(self, **params: Unpack[VkBoardCommentsDefaultParams]) -> VkBoardCommentsResponse: ...
    @overload
    async def board_topics(self, **params: Unpack[VkBoardTopicsStreamParams]) -> BinaryIO: ...
    @overload
    async def board_topics(self, **params: Unpack[VkBoardTopicsTextResponseParams]) -> str: ...
    @overload
    async def board_topics(self, **params: Unpack[VkBoardTopicsDefaultParams]) -> VkBoardTopicsResponse: ...
    @overload
    async def catalog_section(self, **params: Unpack[VkCatalogSectionStreamParams]) -> BinaryIO: ...
    @overload
    async def catalog_section(self, **params: Unpack[VkCatalogSectionTextResponseParams]) -> str: ...
    @overload
    async def catalog_section(self, **params: Unpack[VkCatalogSectionDefaultParams]) -> VkCatalogSectionResponse: ...
    @overload
    async def cities(self, **params: Unpack[VkCitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def cities(self, **params: Unpack[VkCitiesTextResponseParams]) -> str: ...
    @overload
    async def cities(self, **params: Unpack[VkCitiesDefaultParams]) -> VkCitiesResponse: ...
    @overload
    async def cities_by_id(self, **params: Unpack[VkCitiesByIdStreamParams]) -> BinaryIO: ...
    @overload
    async def cities_by_id(self, **params: Unpack[VkCitiesByIdTextResponseParams]) -> str: ...
    @overload
    async def cities_by_id(self, **params: Unpack[VkCitiesByIdDefaultParams]) -> VkCitiesByIdResponse: ...
    @overload
    async def clips(self, **params: Unpack[VkClipsStreamParams]) -> BinaryIO: ...
    @overload
    async def clips(self, **params: Unpack[VkClipsTextResponseParams]) -> str: ...
    @overload
    async def clips(self, **params: Unpack[VkClipsDefaultParams]) -> VkClipsResponse: ...
    @overload
    async def countries(self, **params: Unpack[VkCountriesStreamParams]) -> BinaryIO: ...
    @overload
    async def countries(self, **params: Unpack[VkCountriesTextResponseParams]) -> str: ...
    @overload
    async def countries(self, **params: Unpack[VkCountriesDefaultParams]) -> VkCountriesResponse: ...
    @overload
    async def group_addresses(self, **params: Unpack[VkGroupAddressesStreamParams]) -> BinaryIO: ...
    @overload
    async def group_addresses(self, **params: Unpack[VkGroupAddressesTextResponseParams]) -> str: ...
    @overload
    async def group_addresses(self, **params: Unpack[VkGroupAddressesDefaultParams]) -> VkGroupAddressesResponse: ...
    @overload
    async def group_members(self, **params: Unpack[VkGroupMembersStreamParams]) -> BinaryIO: ...
    @overload
    async def group_members(self, **params: Unpack[VkGroupMembersTextResponseParams]) -> str: ...
    @overload
    async def group_members(self, **params: Unpack[VkGroupMembersDefaultParams]) -> VkGroupMembersResponse: ...
    @overload
    async def group_online_status(self, **params: Unpack[VkGroupOnlineStatusStreamParams]) -> BinaryIO: ...
    @overload
    async def group_online_status(self, **params: Unpack[VkGroupOnlineStatusTextResponseParams]) -> str: ...
    @overload
    async def group_online_status(self, **params: Unpack[VkGroupOnlineStatusDefaultParams]) -> VkGroupOnlineStatusResponse: ...
    @overload
    async def groups(self, **params: Unpack[VkGroupsStreamParams]) -> BinaryIO: ...
    @overload
    async def groups(self, **params: Unpack[VkGroupsTextResponseParams]) -> str: ...
    @overload
    async def groups(self, **params: Unpack[VkGroupsDefaultParams]) -> VkGroupsResponse: ...
    @overload
    async def market(self, **params: Unpack[VkMarketStreamParams]) -> BinaryIO: ...
    @overload
    async def market(self, **params: Unpack[VkMarketTextResponseParams]) -> str: ...
    @overload
    async def market(self, **params: Unpack[VkMarketDefaultParams]) -> VkMarketResponse: ...
    @overload
    async def market_albums(self, **params: Unpack[VkMarketAlbumsStreamParams]) -> BinaryIO: ...
    @overload
    async def market_albums(self, **params: Unpack[VkMarketAlbumsTextResponseParams]) -> str: ...
    @overload
    async def market_albums(self, **params: Unpack[VkMarketAlbumsDefaultParams]) -> VkMarketAlbumsResponse: ...
    @overload
    async def market_categories(self, **params: Unpack[VkMarketCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def market_categories(self, **params: Unpack[VkMarketCategoriesTextResponseParams]) -> str: ...
    @overload
    async def market_categories(self, **params: Unpack[VkMarketCategoriesDefaultParams]) -> VkMarketCategoriesResponse: ...
    @overload
    async def market_comments(self, **params: Unpack[VkMarketCommentsStreamParams]) -> BinaryIO: ...
    @overload
    async def market_comments(self, **params: Unpack[VkMarketCommentsTextResponseParams]) -> str: ...
    @overload
    async def market_comments(self, **params: Unpack[VkMarketCommentsDefaultParams]) -> VkMarketCommentsResponse: ...
    @overload
    async def market_items(self, **params: Unpack[VkMarketItemsStreamParams]) -> BinaryIO: ...
    @overload
    async def market_items(self, **params: Unpack[VkMarketItemsTextResponseParams]) -> str: ...
    @overload
    async def market_items(self, **params: Unpack[VkMarketItemsDefaultParams]) -> VkMarketItemsResponse: ...
    @overload
    async def music_artist(self, **params: Unpack[VkMusicArtistStreamParams]) -> BinaryIO: ...
    @overload
    async def music_artist(self, **params: Unpack[VkMusicArtistTextResponseParams]) -> str: ...
    @overload
    async def music_artist(self, **params: Unpack[VkMusicArtistDefaultParams]) -> VkMusicArtistResponse: ...
    @overload
    async def music_catalog(self, **params: Unpack[VkMusicCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def music_catalog(self, **params: Unpack[VkMusicCatalogTextResponseParams]) -> str: ...
    @overload
    async def music_catalog(self, **params: Unpack[VkMusicCatalogDefaultParams]) -> VkMusicCatalogResponse: ...
    @overload
    async def music_curator(self, **params: Unpack[VkMusicCuratorStreamParams]) -> BinaryIO: ...
    @overload
    async def music_curator(self, **params: Unpack[VkMusicCuratorTextResponseParams]) -> str: ...
    @overload
    async def music_curator(self, **params: Unpack[VkMusicCuratorDefaultParams]) -> VkMusicCuratorResponse: ...
    @overload
    async def music_playlist(self, **params: Unpack[VkMusicPlaylistStreamParams]) -> BinaryIO: ...
    @overload
    async def music_playlist(self, **params: Unpack[VkMusicPlaylistTextResponseParams]) -> str: ...
    @overload
    async def music_playlist(self, **params: Unpack[VkMusicPlaylistDefaultParams]) -> VkMusicPlaylistResponse: ...
    @overload
    async def music_queue(self, **params: Unpack[VkMusicQueueStreamParams]) -> BinaryIO: ...
    @overload
    async def music_queue(self, **params: Unpack[VkMusicQueueTextResponseParams]) -> str: ...
    @overload
    async def music_queue(self, **params: Unpack[VkMusicQueueDefaultParams]) -> VkMusicQueueResponse: ...
    @overload
    async def music_tracks(self, **params: Unpack[VkMusicTracksStreamParams]) -> BinaryIO: ...
    @overload
    async def music_tracks(self, **params: Unpack[VkMusicTracksTextResponseParams]) -> str: ...
    @overload
    async def music_tracks(self, **params: Unpack[VkMusicTracksDefaultParams]) -> VkMusicTracksResponse: ...
    @overload
    async def photos(self, **params: Unpack[VkPhotosStreamParams]) -> BinaryIO: ...
    @overload
    async def photos(self, **params: Unpack[VkPhotosTextResponseParams]) -> str: ...
    @overload
    async def photos(self, **params: Unpack[VkPhotosDefaultParams]) -> VkPhotosResponse: ...
    @overload
    async def photos_all(self, **params: Unpack[VkPhotosAllStreamParams]) -> BinaryIO: ...
    @overload
    async def photos_all(self, **params: Unpack[VkPhotosAllTextResponseParams]) -> str: ...
    @overload
    async def photos_all(self, **params: Unpack[VkPhotosAllDefaultParams]) -> VkPhotosAllResponse: ...
    @overload
    async def podcast_episodes(self, **params: Unpack[VkPodcastEpisodesStreamParams]) -> BinaryIO: ...
    @overload
    async def podcast_episodes(self, **params: Unpack[VkPodcastEpisodesTextResponseParams]) -> str: ...
    @overload
    async def podcast_episodes(self, **params: Unpack[VkPodcastEpisodesDefaultParams]) -> VkPodcastEpisodesResponse: ...
    @overload
    async def resolve(self, **params: Unpack[VkResolveStreamParams]) -> BinaryIO: ...
    @overload
    async def resolve(self, **params: Unpack[VkResolveTextResponseParams]) -> str: ...
    @overload
    async def resolve(self, **params: Unpack[VkResolveDefaultParams]) -> VkResolveResponse: ...
    @overload
    async def schools(self, **params: Unpack[VkSchoolsStreamParams]) -> BinaryIO: ...
    @overload
    async def schools(self, **params: Unpack[VkSchoolsTextResponseParams]) -> str: ...
    @overload
    async def schools(self, **params: Unpack[VkSchoolsDefaultParams]) -> VkSchoolsResponse: ...
    @overload
    async def status(self, **params: Unpack[VkStatusStreamParams]) -> BinaryIO: ...
    @overload
    async def status(self, **params: Unpack[VkStatusTextResponseParams]) -> str: ...
    @overload
    async def status(self, **params: Unpack[VkStatusDefaultParams]) -> VkStatusResponse: ...
    @overload
    async def universities(self, **params: Unpack[VkUniversitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def universities(self, **params: Unpack[VkUniversitiesTextResponseParams]) -> str: ...
    @overload
    async def universities(self, **params: Unpack[VkUniversitiesDefaultParams]) -> VkUniversitiesResponse: ...
    @overload
    async def user_followers(self, **params: Unpack[VkUserFollowersStreamParams]) -> BinaryIO: ...
    @overload
    async def user_followers(self, **params: Unpack[VkUserFollowersTextResponseParams]) -> str: ...
    @overload
    async def user_followers(self, **params: Unpack[VkUserFollowersDefaultParams]) -> VkUserFollowersResponse: ...
    @overload
    async def user_friends(self, **params: Unpack[VkUserFriendsStreamParams]) -> BinaryIO: ...
    @overload
    async def user_friends(self, **params: Unpack[VkUserFriendsTextResponseParams]) -> str: ...
    @overload
    async def user_friends(self, **params: Unpack[VkUserFriendsDefaultParams]) -> VkUserFriendsResponse: ...
    @overload
    async def user_gifts(self, **params: Unpack[VkUserGiftsStreamParams]) -> BinaryIO: ...
    @overload
    async def user_gifts(self, **params: Unpack[VkUserGiftsTextResponseParams]) -> str: ...
    @overload
    async def user_gifts(self, **params: Unpack[VkUserGiftsDefaultParams]) -> VkUserGiftsResponse: ...
    @overload
    async def user_groups(self, **params: Unpack[VkUserGroupsStreamParams]) -> BinaryIO: ...
    @overload
    async def user_groups(self, **params: Unpack[VkUserGroupsTextResponseParams]) -> str: ...
    @overload
    async def user_groups(self, **params: Unpack[VkUserGroupsDefaultParams]) -> VkUserGroupsResponse: ...
    @overload
    async def user_subscriptions(self, **params: Unpack[VkUserSubscriptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def user_subscriptions(self, **params: Unpack[VkUserSubscriptionsTextResponseParams]) -> str: ...
    @overload
    async def user_subscriptions(self, **params: Unpack[VkUserSubscriptionsDefaultParams]) -> VkUserSubscriptionsResponse: ...
    @overload
    async def users(self, **params: Unpack[VkUsersStreamParams]) -> BinaryIO: ...
    @overload
    async def users(self, **params: Unpack[VkUsersTextResponseParams]) -> str: ...
    @overload
    async def users(self, **params: Unpack[VkUsersDefaultParams]) -> VkUsersResponse: ...
    @overload
    async def video_album(self, **params: Unpack[VkVideoAlbumStreamParams]) -> BinaryIO: ...
    @overload
    async def video_album(self, **params: Unpack[VkVideoAlbumTextResponseParams]) -> str: ...
    @overload
    async def video_album(self, **params: Unpack[VkVideoAlbumDefaultParams]) -> VkVideoAlbumResponse: ...
    @overload
    async def video_albums(self, **params: Unpack[VkVideoAlbumsStreamParams]) -> BinaryIO: ...
    @overload
    async def video_albums(self, **params: Unpack[VkVideoAlbumsTextResponseParams]) -> str: ...
    @overload
    async def video_albums(self, **params: Unpack[VkVideoAlbumsDefaultParams]) -> VkVideoAlbumsResponse: ...
    @overload
    async def video_catalog(self, **params: Unpack[VkVideoCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def video_catalog(self, **params: Unpack[VkVideoCatalogTextResponseParams]) -> str: ...
    @overload
    async def video_catalog(self, **params: Unpack[VkVideoCatalogDefaultParams]) -> VkVideoCatalogResponse: ...
    @overload
    async def video_comments(self, **params: Unpack[VkVideoCommentsStreamParams]) -> BinaryIO: ...
    @overload
    async def video_comments(self, **params: Unpack[VkVideoCommentsTextResponseParams]) -> str: ...
    @overload
    async def video_comments(self, **params: Unpack[VkVideoCommentsDefaultParams]) -> VkVideoCommentsResponse: ...
    @overload
    async def video_search(self, **params: Unpack[VkVideoSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def video_search(self, **params: Unpack[VkVideoSearchTextResponseParams]) -> str: ...
    @overload
    async def video_search(self, **params: Unpack[VkVideoSearchDefaultParams]) -> VkVideoSearchResponse: ...
    @overload
    async def videos(self, **params: Unpack[VkVideosStreamParams]) -> BinaryIO: ...
    @overload
    async def videos(self, **params: Unpack[VkVideosTextResponseParams]) -> str: ...
    @overload
    async def videos(self, **params: Unpack[VkVideosDefaultParams]) -> VkVideosResponse: ...
    @overload
    async def wall(self, **params: Unpack[VkWallStreamParams]) -> BinaryIO: ...
    @overload
    async def wall(self, **params: Unpack[VkWallTextResponseParams]) -> str: ...
    @overload
    async def wall(self, **params: Unpack[VkWallDefaultParams]) -> VkWallResponse: ...
    @overload
    async def wall_comments(self, **params: Unpack[VkWallCommentsStreamParams]) -> BinaryIO: ...
    @overload
    async def wall_comments(self, **params: Unpack[VkWallCommentsTextResponseParams]) -> str: ...
    @overload
    async def wall_comments(self, **params: Unpack[VkWallCommentsDefaultParams]) -> VkWallCommentsResponse: ...
    @overload
    async def wall_posts(self, **params: Unpack[VkWallPostsStreamParams]) -> BinaryIO: ...
    @overload
    async def wall_posts(self, **params: Unpack[VkWallPostsTextResponseParams]) -> str: ...
    @overload
    async def wall_posts(self, **params: Unpack[VkWallPostsDefaultParams]) -> VkWallPostsResponse: ...
    @overload
    async def wall_search(self, **params: Unpack[VkWallSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def wall_search(self, **params: Unpack[VkWallSearchTextResponseParams]) -> str: ...
    @overload
    async def wall_search(self, **params: Unpack[VkWallSearchDefaultParams]) -> VkWallSearchResponse: ...

class _AsyncVkGroup:
    @overload
    async def apps(self, **params: Unpack[VkAppsStreamParams]) -> BinaryIO: ...
    @overload
    async def apps(self, **params: Unpack[VkAppsTextResponseParams]) -> str: ...
    @overload
    async def apps(self, **params: Unpack[VkAppsDefaultParams]) -> VkAppsResponse: ...
    @overload
    async def articles(self, **params: Unpack[VkArticlesStreamParams]) -> BinaryIO: ...
    @overload
    async def articles(self, **params: Unpack[VkArticlesTextResponseParams]) -> str: ...
    @overload
    async def articles(self, **params: Unpack[VkArticlesDefaultParams]) -> VkArticlesResponse: ...
    @overload
    async def board_comments(self, **params: Unpack[VkBoardCommentsStreamParams]) -> BinaryIO: ...
    @overload
    async def board_comments(self, **params: Unpack[VkBoardCommentsTextResponseParams]) -> str: ...
    @overload
    async def board_comments(self, **params: Unpack[VkBoardCommentsDefaultParams]) -> VkBoardCommentsResponse: ...
    @overload
    async def board_topics(self, **params: Unpack[VkBoardTopicsStreamParams]) -> BinaryIO: ...
    @overload
    async def board_topics(self, **params: Unpack[VkBoardTopicsTextResponseParams]) -> str: ...
    @overload
    async def board_topics(self, **params: Unpack[VkBoardTopicsDefaultParams]) -> VkBoardTopicsResponse: ...
    @overload
    async def catalog_section(self, **params: Unpack[VkCatalogSectionStreamParams]) -> BinaryIO: ...
    @overload
    async def catalog_section(self, **params: Unpack[VkCatalogSectionTextResponseParams]) -> str: ...
    @overload
    async def catalog_section(self, **params: Unpack[VkCatalogSectionDefaultParams]) -> VkCatalogSectionResponse: ...
    @overload
    async def cities(self, **params: Unpack[VkCitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def cities(self, **params: Unpack[VkCitiesTextResponseParams]) -> str: ...
    @overload
    async def cities(self, **params: Unpack[VkCitiesDefaultParams]) -> VkCitiesResponse: ...
    @overload
    async def cities_by_id(self, **params: Unpack[VkCitiesByIdStreamParams]) -> BinaryIO: ...
    @overload
    async def cities_by_id(self, **params: Unpack[VkCitiesByIdTextResponseParams]) -> str: ...
    @overload
    async def cities_by_id(self, **params: Unpack[VkCitiesByIdDefaultParams]) -> VkCitiesByIdResponse: ...
    @overload
    async def clips(self, **params: Unpack[VkClipsStreamParams]) -> BinaryIO: ...
    @overload
    async def clips(self, **params: Unpack[VkClipsTextResponseParams]) -> str: ...
    @overload
    async def clips(self, **params: Unpack[VkClipsDefaultParams]) -> VkClipsResponse: ...
    @overload
    async def countries(self, **params: Unpack[VkCountriesStreamParams]) -> BinaryIO: ...
    @overload
    async def countries(self, **params: Unpack[VkCountriesTextResponseParams]) -> str: ...
    @overload
    async def countries(self, **params: Unpack[VkCountriesDefaultParams]) -> VkCountriesResponse: ...
    @overload
    async def group_addresses(self, **params: Unpack[VkGroupAddressesStreamParams]) -> BinaryIO: ...
    @overload
    async def group_addresses(self, **params: Unpack[VkGroupAddressesTextResponseParams]) -> str: ...
    @overload
    async def group_addresses(self, **params: Unpack[VkGroupAddressesDefaultParams]) -> VkGroupAddressesResponse: ...
    @overload
    async def group_members(self, **params: Unpack[VkGroupMembersStreamParams]) -> BinaryIO: ...
    @overload
    async def group_members(self, **params: Unpack[VkGroupMembersTextResponseParams]) -> str: ...
    @overload
    async def group_members(self, **params: Unpack[VkGroupMembersDefaultParams]) -> VkGroupMembersResponse: ...
    @overload
    async def group_online_status(self, **params: Unpack[VkGroupOnlineStatusStreamParams]) -> BinaryIO: ...
    @overload
    async def group_online_status(self, **params: Unpack[VkGroupOnlineStatusTextResponseParams]) -> str: ...
    @overload
    async def group_online_status(self, **params: Unpack[VkGroupOnlineStatusDefaultParams]) -> VkGroupOnlineStatusResponse: ...
    @overload
    async def groups(self, **params: Unpack[VkGroupsStreamParams]) -> BinaryIO: ...
    @overload
    async def groups(self, **params: Unpack[VkGroupsTextResponseParams]) -> str: ...
    @overload
    async def groups(self, **params: Unpack[VkGroupsDefaultParams]) -> VkGroupsResponse: ...
    @overload
    async def market(self, **params: Unpack[VkMarketStreamParams]) -> BinaryIO: ...
    @overload
    async def market(self, **params: Unpack[VkMarketTextResponseParams]) -> str: ...
    @overload
    async def market(self, **params: Unpack[VkMarketDefaultParams]) -> VkMarketResponse: ...
    @overload
    async def market_albums(self, **params: Unpack[VkMarketAlbumsStreamParams]) -> BinaryIO: ...
    @overload
    async def market_albums(self, **params: Unpack[VkMarketAlbumsTextResponseParams]) -> str: ...
    @overload
    async def market_albums(self, **params: Unpack[VkMarketAlbumsDefaultParams]) -> VkMarketAlbumsResponse: ...
    @overload
    async def market_categories(self, **params: Unpack[VkMarketCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def market_categories(self, **params: Unpack[VkMarketCategoriesTextResponseParams]) -> str: ...
    @overload
    async def market_categories(self, **params: Unpack[VkMarketCategoriesDefaultParams]) -> VkMarketCategoriesResponse: ...
    @overload
    async def market_comments(self, **params: Unpack[VkMarketCommentsStreamParams]) -> BinaryIO: ...
    @overload
    async def market_comments(self, **params: Unpack[VkMarketCommentsTextResponseParams]) -> str: ...
    @overload
    async def market_comments(self, **params: Unpack[VkMarketCommentsDefaultParams]) -> VkMarketCommentsResponse: ...
    @overload
    async def market_items(self, **params: Unpack[VkMarketItemsStreamParams]) -> BinaryIO: ...
    @overload
    async def market_items(self, **params: Unpack[VkMarketItemsTextResponseParams]) -> str: ...
    @overload
    async def market_items(self, **params: Unpack[VkMarketItemsDefaultParams]) -> VkMarketItemsResponse: ...
    @overload
    async def music_artist(self, **params: Unpack[VkMusicArtistStreamParams]) -> BinaryIO: ...
    @overload
    async def music_artist(self, **params: Unpack[VkMusicArtistTextResponseParams]) -> str: ...
    @overload
    async def music_artist(self, **params: Unpack[VkMusicArtistDefaultParams]) -> VkMusicArtistResponse: ...
    @overload
    async def music_catalog(self, **params: Unpack[VkMusicCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def music_catalog(self, **params: Unpack[VkMusicCatalogTextResponseParams]) -> str: ...
    @overload
    async def music_catalog(self, **params: Unpack[VkMusicCatalogDefaultParams]) -> VkMusicCatalogResponse: ...
    @overload
    async def music_curator(self, **params: Unpack[VkMusicCuratorStreamParams]) -> BinaryIO: ...
    @overload
    async def music_curator(self, **params: Unpack[VkMusicCuratorTextResponseParams]) -> str: ...
    @overload
    async def music_curator(self, **params: Unpack[VkMusicCuratorDefaultParams]) -> VkMusicCuratorResponse: ...
    @overload
    async def music_playlist(self, **params: Unpack[VkMusicPlaylistStreamParams]) -> BinaryIO: ...
    @overload
    async def music_playlist(self, **params: Unpack[VkMusicPlaylistTextResponseParams]) -> str: ...
    @overload
    async def music_playlist(self, **params: Unpack[VkMusicPlaylistDefaultParams]) -> VkMusicPlaylistResponse: ...
    @overload
    async def music_queue(self, **params: Unpack[VkMusicQueueStreamParams]) -> BinaryIO: ...
    @overload
    async def music_queue(self, **params: Unpack[VkMusicQueueTextResponseParams]) -> str: ...
    @overload
    async def music_queue(self, **params: Unpack[VkMusicQueueDefaultParams]) -> VkMusicQueueResponse: ...
    @overload
    async def music_tracks(self, **params: Unpack[VkMusicTracksStreamParams]) -> BinaryIO: ...
    @overload
    async def music_tracks(self, **params: Unpack[VkMusicTracksTextResponseParams]) -> str: ...
    @overload
    async def music_tracks(self, **params: Unpack[VkMusicTracksDefaultParams]) -> VkMusicTracksResponse: ...
    @overload
    async def photos(self, **params: Unpack[VkPhotosStreamParams]) -> BinaryIO: ...
    @overload
    async def photos(self, **params: Unpack[VkPhotosTextResponseParams]) -> str: ...
    @overload
    async def photos(self, **params: Unpack[VkPhotosDefaultParams]) -> VkPhotosResponse: ...
    @overload
    async def photos_all(self, **params: Unpack[VkPhotosAllStreamParams]) -> BinaryIO: ...
    @overload
    async def photos_all(self, **params: Unpack[VkPhotosAllTextResponseParams]) -> str: ...
    @overload
    async def photos_all(self, **params: Unpack[VkPhotosAllDefaultParams]) -> VkPhotosAllResponse: ...
    @overload
    async def podcast_episodes(self, **params: Unpack[VkPodcastEpisodesStreamParams]) -> BinaryIO: ...
    @overload
    async def podcast_episodes(self, **params: Unpack[VkPodcastEpisodesTextResponseParams]) -> str: ...
    @overload
    async def podcast_episodes(self, **params: Unpack[VkPodcastEpisodesDefaultParams]) -> VkPodcastEpisodesResponse: ...
    @overload
    async def resolve(self, **params: Unpack[VkResolveStreamParams]) -> BinaryIO: ...
    @overload
    async def resolve(self, **params: Unpack[VkResolveTextResponseParams]) -> str: ...
    @overload
    async def resolve(self, **params: Unpack[VkResolveDefaultParams]) -> VkResolveResponse: ...
    @overload
    async def schools(self, **params: Unpack[VkSchoolsStreamParams]) -> BinaryIO: ...
    @overload
    async def schools(self, **params: Unpack[VkSchoolsTextResponseParams]) -> str: ...
    @overload
    async def schools(self, **params: Unpack[VkSchoolsDefaultParams]) -> VkSchoolsResponse: ...
    @overload
    async def status(self, **params: Unpack[VkStatusStreamParams]) -> BinaryIO: ...
    @overload
    async def status(self, **params: Unpack[VkStatusTextResponseParams]) -> str: ...
    @overload
    async def status(self, **params: Unpack[VkStatusDefaultParams]) -> VkStatusResponse: ...
    @overload
    async def universities(self, **params: Unpack[VkUniversitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def universities(self, **params: Unpack[VkUniversitiesTextResponseParams]) -> str: ...
    @overload
    async def universities(self, **params: Unpack[VkUniversitiesDefaultParams]) -> VkUniversitiesResponse: ...
    @overload
    async def user_followers(self, **params: Unpack[VkUserFollowersStreamParams]) -> BinaryIO: ...
    @overload
    async def user_followers(self, **params: Unpack[VkUserFollowersTextResponseParams]) -> str: ...
    @overload
    async def user_followers(self, **params: Unpack[VkUserFollowersDefaultParams]) -> VkUserFollowersResponse: ...
    @overload
    async def user_friends(self, **params: Unpack[VkUserFriendsStreamParams]) -> BinaryIO: ...
    @overload
    async def user_friends(self, **params: Unpack[VkUserFriendsTextResponseParams]) -> str: ...
    @overload
    async def user_friends(self, **params: Unpack[VkUserFriendsDefaultParams]) -> VkUserFriendsResponse: ...
    @overload
    async def user_gifts(self, **params: Unpack[VkUserGiftsStreamParams]) -> BinaryIO: ...
    @overload
    async def user_gifts(self, **params: Unpack[VkUserGiftsTextResponseParams]) -> str: ...
    @overload
    async def user_gifts(self, **params: Unpack[VkUserGiftsDefaultParams]) -> VkUserGiftsResponse: ...
    @overload
    async def user_groups(self, **params: Unpack[VkUserGroupsStreamParams]) -> BinaryIO: ...
    @overload
    async def user_groups(self, **params: Unpack[VkUserGroupsTextResponseParams]) -> str: ...
    @overload
    async def user_groups(self, **params: Unpack[VkUserGroupsDefaultParams]) -> VkUserGroupsResponse: ...
    @overload
    async def user_subscriptions(self, **params: Unpack[VkUserSubscriptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def user_subscriptions(self, **params: Unpack[VkUserSubscriptionsTextResponseParams]) -> str: ...
    @overload
    async def user_subscriptions(self, **params: Unpack[VkUserSubscriptionsDefaultParams]) -> VkUserSubscriptionsResponse: ...
    @overload
    async def users(self, **params: Unpack[VkUsersStreamParams]) -> BinaryIO: ...
    @overload
    async def users(self, **params: Unpack[VkUsersTextResponseParams]) -> str: ...
    @overload
    async def users(self, **params: Unpack[VkUsersDefaultParams]) -> VkUsersResponse: ...
    @overload
    async def video_album(self, **params: Unpack[VkVideoAlbumStreamParams]) -> BinaryIO: ...
    @overload
    async def video_album(self, **params: Unpack[VkVideoAlbumTextResponseParams]) -> str: ...
    @overload
    async def video_album(self, **params: Unpack[VkVideoAlbumDefaultParams]) -> VkVideoAlbumResponse: ...
    @overload
    async def video_albums(self, **params: Unpack[VkVideoAlbumsStreamParams]) -> BinaryIO: ...
    @overload
    async def video_albums(self, **params: Unpack[VkVideoAlbumsTextResponseParams]) -> str: ...
    @overload
    async def video_albums(self, **params: Unpack[VkVideoAlbumsDefaultParams]) -> VkVideoAlbumsResponse: ...
    @overload
    async def video_catalog(self, **params: Unpack[VkVideoCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def video_catalog(self, **params: Unpack[VkVideoCatalogTextResponseParams]) -> str: ...
    @overload
    async def video_catalog(self, **params: Unpack[VkVideoCatalogDefaultParams]) -> VkVideoCatalogResponse: ...
    @overload
    async def video_comments(self, **params: Unpack[VkVideoCommentsStreamParams]) -> BinaryIO: ...
    @overload
    async def video_comments(self, **params: Unpack[VkVideoCommentsTextResponseParams]) -> str: ...
    @overload
    async def video_comments(self, **params: Unpack[VkVideoCommentsDefaultParams]) -> VkVideoCommentsResponse: ...
    @overload
    async def video_search(self, **params: Unpack[VkVideoSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def video_search(self, **params: Unpack[VkVideoSearchTextResponseParams]) -> str: ...
    @overload
    async def video_search(self, **params: Unpack[VkVideoSearchDefaultParams]) -> VkVideoSearchResponse: ...
    @overload
    async def videos(self, **params: Unpack[VkVideosStreamParams]) -> BinaryIO: ...
    @overload
    async def videos(self, **params: Unpack[VkVideosTextResponseParams]) -> str: ...
    @overload
    async def videos(self, **params: Unpack[VkVideosDefaultParams]) -> VkVideosResponse: ...
    @overload
    async def wall(self, **params: Unpack[VkWallStreamParams]) -> BinaryIO: ...
    @overload
    async def wall(self, **params: Unpack[VkWallTextResponseParams]) -> str: ...
    @overload
    async def wall(self, **params: Unpack[VkWallDefaultParams]) -> VkWallResponse: ...
    @overload
    async def wall_comments(self, **params: Unpack[VkWallCommentsStreamParams]) -> BinaryIO: ...
    @overload
    async def wall_comments(self, **params: Unpack[VkWallCommentsTextResponseParams]) -> str: ...
    @overload
    async def wall_comments(self, **params: Unpack[VkWallCommentsDefaultParams]) -> VkWallCommentsResponse: ...
    @overload
    async def wall_posts(self, **params: Unpack[VkWallPostsStreamParams]) -> BinaryIO: ...
    @overload
    async def wall_posts(self, **params: Unpack[VkWallPostsTextResponseParams]) -> str: ...
    @overload
    async def wall_posts(self, **params: Unpack[VkWallPostsDefaultParams]) -> VkWallPostsResponse: ...
    @overload
    async def wall_search(self, **params: Unpack[VkWallSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def wall_search(self, **params: Unpack[VkWallSearchTextResponseParams]) -> str: ...
    @overload
    async def wall_search(self, **params: Unpack[VkWallSearchDefaultParams]) -> VkWallSearchResponse: ...

VkAppsDefaultParams = TypedDict('VkAppsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'filter': NotRequired[Literal['recommended', 'featured', 'new']],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'extended': NotRequired[bool],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkAppsTextResponseParams = TypedDict('VkAppsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'filter': NotRequired[Literal['recommended', 'featured', 'new']],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'extended': NotRequired[bool],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkAppsStreamParams = TypedDict('VkAppsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'filter': NotRequired[Literal['recommended', 'featured', 'new']],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'extended': NotRequired[bool],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkArticlesDefaultParams = TypedDict('VkArticlesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'owner_id': Required[int],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkArticlesTextResponseParams = TypedDict('VkArticlesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'owner_id': Required[int],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkArticlesStreamParams = TypedDict('VkArticlesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'owner_id': Required[int],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkBoardCommentsDefaultParams = TypedDict('VkBoardCommentsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'group_id': Required[int],
    'topic_id': Required[int],
    'need_likes': NotRequired[bool],
    'start_comment_id': NotRequired[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'extended': NotRequired[bool],
    'sort': NotRequired[Literal['asc', 'desc']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkBoardCommentsTextResponseParams = TypedDict('VkBoardCommentsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'group_id': Required[int],
    'topic_id': Required[int],
    'need_likes': NotRequired[bool],
    'start_comment_id': NotRequired[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'extended': NotRequired[bool],
    'sort': NotRequired[Literal['asc', 'desc']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkBoardCommentsStreamParams = TypedDict('VkBoardCommentsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'group_id': Required[int],
    'topic_id': Required[int],
    'need_likes': NotRequired[bool],
    'start_comment_id': NotRequired[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'extended': NotRequired[bool],
    'sort': NotRequired[Literal['asc', 'desc']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkBoardTopicsDefaultParams = TypedDict('VkBoardTopicsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'group_id': Required[int],
    'topic_ids': NotRequired[str],
    'order': NotRequired[Literal['1', '2', '-1', '-2', '0']],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'extended': NotRequired[bool],
    'preview': NotRequired[Literal['0', '1', '2']],
    'preview_length': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkBoardTopicsTextResponseParams = TypedDict('VkBoardTopicsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'group_id': Required[int],
    'topic_ids': NotRequired[str],
    'order': NotRequired[Literal['1', '2', '-1', '-2', '0']],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'extended': NotRequired[bool],
    'preview': NotRequired[Literal['0', '1', '2']],
    'preview_length': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkBoardTopicsStreamParams = TypedDict('VkBoardTopicsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'group_id': Required[int],
    'topic_ids': NotRequired[str],
    'order': NotRequired[Literal['1', '2', '-1', '-2', '0']],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'extended': NotRequired[bool],
    'preview': NotRequired[Literal['0', '1', '2']],
    'preview_length': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkCatalogSectionDefaultParams = TypedDict('VkCatalogSectionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'section_id': Required[str],
    'start_from': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkCatalogSectionTextResponseParams = TypedDict('VkCatalogSectionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'section_id': Required[str],
    'start_from': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkCatalogSectionStreamParams = TypedDict('VkCatalogSectionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'section_id': Required[str],
    'start_from': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkCitiesDefaultParams = TypedDict('VkCitiesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'country_id': Required[int],
    'q': NotRequired[str],
    'need_all': NotRequired[bool],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkCitiesTextResponseParams = TypedDict('VkCitiesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'country_id': Required[int],
    'q': NotRequired[str],
    'need_all': NotRequired[bool],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkCitiesStreamParams = TypedDict('VkCitiesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'country_id': Required[int],
    'q': NotRequired[str],
    'need_all': NotRequired[bool],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkCitiesByIdDefaultParams = TypedDict('VkCitiesByIdDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'city_ids': Required[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkCitiesByIdTextResponseParams = TypedDict('VkCitiesByIdTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'city_ids': Required[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkCitiesByIdStreamParams = TypedDict('VkCitiesByIdStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'city_ids': Required[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkClipsDefaultParams = TypedDict('VkClipsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'owner_id': Required[int],
    'count': NotRequired[int],
    'start_from': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkClipsTextResponseParams = TypedDict('VkClipsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'owner_id': Required[int],
    'count': NotRequired[int],
    'start_from': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkClipsStreamParams = TypedDict('VkClipsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'owner_id': Required[int],
    'count': NotRequired[int],
    'start_from': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkCountriesDefaultParams = TypedDict('VkCountriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'country_ids': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkCountriesTextResponseParams = TypedDict('VkCountriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'country_ids': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkCountriesStreamParams = TypedDict('VkCountriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'country_ids': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkGroupAddressesDefaultParams = TypedDict('VkGroupAddressesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'group_id': Required[int],
    'address_ids': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkGroupAddressesTextResponseParams = TypedDict('VkGroupAddressesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'group_id': Required[int],
    'address_ids': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkGroupAddressesStreamParams = TypedDict('VkGroupAddressesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'group_id': Required[int],
    'address_ids': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkGroupMembersDefaultParams = TypedDict('VkGroupMembersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'group_id': Required[str],
    'sort': NotRequired[Literal['id_asc', 'id_desc']],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkGroupMembersTextResponseParams = TypedDict('VkGroupMembersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'group_id': Required[str],
    'sort': NotRequired[Literal['id_asc', 'id_desc']],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkGroupMembersStreamParams = TypedDict('VkGroupMembersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'group_id': Required[str],
    'sort': NotRequired[Literal['id_asc', 'id_desc']],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkGroupOnlineStatusDefaultParams = TypedDict('VkGroupOnlineStatusDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'group_id': Required[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkGroupOnlineStatusTextResponseParams = TypedDict('VkGroupOnlineStatusTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'group_id': Required[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkGroupOnlineStatusStreamParams = TypedDict('VkGroupOnlineStatusStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'group_id': Required[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkGroupsDefaultParams = TypedDict('VkGroupsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'group_ids': Required[str],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkGroupsTextResponseParams = TypedDict('VkGroupsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'group_ids': Required[str],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkGroupsStreamParams = TypedDict('VkGroupsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'group_ids': Required[str],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMarketDefaultParams = TypedDict('VkMarketDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'owner_id': Required[int],
    'album_id': NotRequired[int],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'extended': NotRequired[bool],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMarketTextResponseParams = TypedDict('VkMarketTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'owner_id': Required[int],
    'album_id': NotRequired[int],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'extended': NotRequired[bool],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMarketStreamParams = TypedDict('VkMarketStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'owner_id': Required[int],
    'album_id': NotRequired[int],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'extended': NotRequired[bool],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMarketAlbumsDefaultParams = TypedDict('VkMarketAlbumsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'owner_id': Required[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMarketAlbumsTextResponseParams = TypedDict('VkMarketAlbumsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'owner_id': Required[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMarketAlbumsStreamParams = TypedDict('VkMarketAlbumsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'owner_id': Required[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMarketCategoriesDefaultParams = TypedDict('VkMarketCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMarketCategoriesTextResponseParams = TypedDict('VkMarketCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMarketCategoriesStreamParams = TypedDict('VkMarketCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMarketCommentsDefaultParams = TypedDict('VkMarketCommentsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'owner_id': Required[int],
    'item_id': Required[int],
    'need_likes': NotRequired[bool],
    'start_comment_id': NotRequired[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMarketCommentsTextResponseParams = TypedDict('VkMarketCommentsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'owner_id': Required[int],
    'item_id': Required[int],
    'need_likes': NotRequired[bool],
    'start_comment_id': NotRequired[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMarketCommentsStreamParams = TypedDict('VkMarketCommentsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'owner_id': Required[int],
    'item_id': Required[int],
    'need_likes': NotRequired[bool],
    'start_comment_id': NotRequired[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMarketItemsDefaultParams = TypedDict('VkMarketItemsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'item_ids': Required[str],
    'extended': NotRequired[bool],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMarketItemsTextResponseParams = TypedDict('VkMarketItemsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'item_ids': Required[str],
    'extended': NotRequired[bool],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMarketItemsStreamParams = TypedDict('VkMarketItemsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'item_ids': Required[str],
    'extended': NotRequired[bool],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicArtistDefaultParams = TypedDict('VkMusicArtistDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'artist_id': Required[str],
    'tab': NotRequired[Literal['top_audios', 'releases', 'albums', 'singles', 'collections', 'featuring_releases', 'editorial_playlists', 'related', 'pages']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicArtistTextResponseParams = TypedDict('VkMusicArtistTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'artist_id': Required[str],
    'tab': NotRequired[Literal['top_audios', 'releases', 'albums', 'singles', 'collections', 'featuring_releases', 'editorial_playlists', 'related', 'pages']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicArtistStreamParams = TypedDict('VkMusicArtistStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'artist_id': Required[str],
    'tab': NotRequired[Literal['top_audios', 'releases', 'albums', 'singles', 'collections', 'featuring_releases', 'editorial_playlists', 'related', 'pages']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicCatalogDefaultParams = TypedDict('VkMusicCatalogDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'section': NotRequired[Literal['curators_genres']],
    'block': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicCatalogTextResponseParams = TypedDict('VkMusicCatalogTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'section': NotRequired[Literal['curators_genres']],
    'block': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicCatalogStreamParams = TypedDict('VkMusicCatalogStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'section': NotRequired[Literal['curators_genres']],
    'block': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicCuratorDefaultParams = TypedDict('VkMusicCuratorDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'curator_id': Required[str],
    'tab': NotRequired[Literal['top_audios', 'playlists']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicCuratorTextResponseParams = TypedDict('VkMusicCuratorTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'curator_id': Required[str],
    'tab': NotRequired[Literal['top_audios', 'playlists']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicCuratorStreamParams = TypedDict('VkMusicCuratorStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'curator_id': Required[str],
    'tab': NotRequired[Literal['top_audios', 'playlists']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicPlaylistDefaultParams = TypedDict('VkMusicPlaylistDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'owner_id': Required[int],
    'playlist_id': Required[int],
    'access_key': NotRequired[str],
    'extra_fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicPlaylistTextResponseParams = TypedDict('VkMusicPlaylistTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'owner_id': Required[int],
    'playlist_id': Required[int],
    'access_key': NotRequired[str],
    'extra_fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicPlaylistStreamParams = TypedDict('VkMusicPlaylistStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'owner_id': Required[int],
    'playlist_id': Required[int],
    'access_key': NotRequired[str],
    'extra_fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicQueueDefaultParams = TypedDict('VkMusicQueueDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'source': Required[Literal['playlist', 'artist', 'curator', 'similar_track', 'catalog', 'wall']],
    'entity_id': Required[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicQueueTextResponseParams = TypedDict('VkMusicQueueTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'source': Required[Literal['playlist', 'artist', 'curator', 'similar_track', 'catalog', 'wall']],
    'entity_id': Required[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicQueueStreamParams = TypedDict('VkMusicQueueStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'source': Required[Literal['playlist', 'artist', 'curator', 'similar_track', 'catalog', 'wall']],
    'entity_id': Required[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicTracksDefaultParams = TypedDict('VkMusicTracksDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'audios': Required[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicTracksTextResponseParams = TypedDict('VkMusicTracksTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'audios': Required[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkMusicTracksStreamParams = TypedDict('VkMusicTracksStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'audios': Required[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkPhotosDefaultParams = TypedDict('VkPhotosDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'owner_id': Required[int],
    'album_id': Required[str],
    'photo_ids': NotRequired[str],
    'rev': NotRequired[bool],
    'extended': NotRequired[bool],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkPhotosTextResponseParams = TypedDict('VkPhotosTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'owner_id': Required[int],
    'album_id': Required[str],
    'photo_ids': NotRequired[str],
    'rev': NotRequired[bool],
    'extended': NotRequired[bool],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkPhotosStreamParams = TypedDict('VkPhotosStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'owner_id': Required[int],
    'album_id': Required[str],
    'photo_ids': NotRequired[str],
    'rev': NotRequired[bool],
    'extended': NotRequired[bool],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkPhotosAllDefaultParams = TypedDict('VkPhotosAllDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'owner_id': Required[int],
    'extended': NotRequired[bool],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'no_service_albums': NotRequired[bool],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkPhotosAllTextResponseParams = TypedDict('VkPhotosAllTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'owner_id': Required[int],
    'extended': NotRequired[bool],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'no_service_albums': NotRequired[bool],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkPhotosAllStreamParams = TypedDict('VkPhotosAllStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'owner_id': Required[int],
    'extended': NotRequired[bool],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'no_service_albums': NotRequired[bool],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkPodcastEpisodesDefaultParams = TypedDict('VkPodcastEpisodesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'owner_id': Required[int],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkPodcastEpisodesTextResponseParams = TypedDict('VkPodcastEpisodesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'owner_id': Required[int],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkPodcastEpisodesStreamParams = TypedDict('VkPodcastEpisodesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'owner_id': Required[int],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkResolveDefaultParams = TypedDict('VkResolveDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'screen_name': Required[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkResolveTextResponseParams = TypedDict('VkResolveTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'screen_name': Required[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkResolveStreamParams = TypedDict('VkResolveStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'screen_name': Required[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkSchoolsDefaultParams = TypedDict('VkSchoolsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'city_id': Required[int],
    'q': NotRequired[str],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkSchoolsTextResponseParams = TypedDict('VkSchoolsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'city_id': Required[int],
    'q': NotRequired[str],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkSchoolsStreamParams = TypedDict('VkSchoolsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'city_id': Required[int],
    'q': NotRequired[str],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkStatusDefaultParams = TypedDict('VkStatusDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'user_id': NotRequired[int],
    'group_id': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkStatusTextResponseParams = TypedDict('VkStatusTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'user_id': NotRequired[int],
    'group_id': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkStatusStreamParams = TypedDict('VkStatusStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'user_id': NotRequired[int],
    'group_id': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUniversitiesDefaultParams = TypedDict('VkUniversitiesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'city_id': Required[int],
    'q': NotRequired[str],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUniversitiesTextResponseParams = TypedDict('VkUniversitiesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'city_id': Required[int],
    'q': NotRequired[str],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUniversitiesStreamParams = TypedDict('VkUniversitiesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'city_id': Required[int],
    'q': NotRequired[str],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUserFollowersDefaultParams = TypedDict('VkUserFollowersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'user_id': Required[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'fields': NotRequired[str],
    'name_case': NotRequired[Literal['nom', 'gen', 'dat', 'acc', 'ins', 'abl']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUserFollowersTextResponseParams = TypedDict('VkUserFollowersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'user_id': Required[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'fields': NotRequired[str],
    'name_case': NotRequired[Literal['nom', 'gen', 'dat', 'acc', 'ins', 'abl']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUserFollowersStreamParams = TypedDict('VkUserFollowersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'user_id': Required[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'fields': NotRequired[str],
    'name_case': NotRequired[Literal['nom', 'gen', 'dat', 'acc', 'ins', 'abl']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUserFriendsDefaultParams = TypedDict('VkUserFriendsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'user_id': Required[int],
    'order': NotRequired[Literal['hints', 'mobile', 'name', 'random', 'smart']],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'fields': NotRequired[str],
    'name_case': NotRequired[Literal['nom', 'gen', 'dat', 'acc', 'ins', 'abl']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUserFriendsTextResponseParams = TypedDict('VkUserFriendsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'user_id': Required[int],
    'order': NotRequired[Literal['hints', 'mobile', 'name', 'random', 'smart']],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'fields': NotRequired[str],
    'name_case': NotRequired[Literal['nom', 'gen', 'dat', 'acc', 'ins', 'abl']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUserFriendsStreamParams = TypedDict('VkUserFriendsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'user_id': Required[int],
    'order': NotRequired[Literal['hints', 'mobile', 'name', 'random', 'smart']],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'fields': NotRequired[str],
    'name_case': NotRequired[Literal['nom', 'gen', 'dat', 'acc', 'ins', 'abl']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUserGiftsDefaultParams = TypedDict('VkUserGiftsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'user_id': Required[int],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUserGiftsTextResponseParams = TypedDict('VkUserGiftsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'user_id': Required[int],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUserGiftsStreamParams = TypedDict('VkUserGiftsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'user_id': Required[int],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUserGroupsDefaultParams = TypedDict('VkUserGroupsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'user_id': Required[int],
    'extended': NotRequired[bool],
    'filter': NotRequired[str],
    'fields': NotRequired[str],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUserGroupsTextResponseParams = TypedDict('VkUserGroupsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'user_id': Required[int],
    'extended': NotRequired[bool],
    'filter': NotRequired[str],
    'fields': NotRequired[str],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUserGroupsStreamParams = TypedDict('VkUserGroupsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'user_id': Required[int],
    'extended': NotRequired[bool],
    'filter': NotRequired[str],
    'fields': NotRequired[str],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUserSubscriptionsDefaultParams = TypedDict('VkUserSubscriptionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'user_id': Required[int],
    'extended': NotRequired[bool],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUserSubscriptionsTextResponseParams = TypedDict('VkUserSubscriptionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'user_id': Required[int],
    'extended': NotRequired[bool],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUserSubscriptionsStreamParams = TypedDict('VkUserSubscriptionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'user_id': Required[int],
    'extended': NotRequired[bool],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUsersDefaultParams = TypedDict('VkUsersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'user_ids': Required[str],
    'fields': NotRequired[str],
    'name_case': NotRequired[Literal['nom', 'gen', 'dat', 'acc', 'ins', 'abl']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUsersTextResponseParams = TypedDict('VkUsersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'user_ids': Required[str],
    'fields': NotRequired[str],
    'name_case': NotRequired[Literal['nom', 'gen', 'dat', 'acc', 'ins', 'abl']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkUsersStreamParams = TypedDict('VkUsersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'user_ids': Required[str],
    'fields': NotRequired[str],
    'name_case': NotRequired[Literal['nom', 'gen', 'dat', 'acc', 'ins', 'abl']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideoAlbumDefaultParams = TypedDict('VkVideoAlbumDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'owner_id': Required[int],
    'album_id': Required[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideoAlbumTextResponseParams = TypedDict('VkVideoAlbumTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'owner_id': Required[int],
    'album_id': Required[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideoAlbumStreamParams = TypedDict('VkVideoAlbumStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'owner_id': Required[int],
    'album_id': Required[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideoAlbumsDefaultParams = TypedDict('VkVideoAlbumsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'owner_id': Required[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'extended': NotRequired[bool],
    'need_system': NotRequired[bool],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideoAlbumsTextResponseParams = TypedDict('VkVideoAlbumsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'owner_id': Required[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'extended': NotRequired[bool],
    'need_system': NotRequired[bool],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideoAlbumsStreamParams = TypedDict('VkVideoAlbumsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'owner_id': Required[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'extended': NotRequired[bool],
    'need_system': NotRequired[bool],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideoCatalogDefaultParams = TypedDict('VkVideoCatalogDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideoCatalogTextResponseParams = TypedDict('VkVideoCatalogTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideoCatalogStreamParams = TypedDict('VkVideoCatalogStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideoCommentsDefaultParams = TypedDict('VkVideoCommentsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'owner_id': Required[int],
    'video_id': Required[int],
    'need_likes': NotRequired[bool],
    'start_comment_id': NotRequired[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc', 'interest']],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'comment_id': NotRequired[int],
    'thread_items_count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideoCommentsTextResponseParams = TypedDict('VkVideoCommentsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'owner_id': Required[int],
    'video_id': Required[int],
    'need_likes': NotRequired[bool],
    'start_comment_id': NotRequired[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc', 'interest']],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'comment_id': NotRequired[int],
    'thread_items_count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideoCommentsStreamParams = TypedDict('VkVideoCommentsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'owner_id': Required[int],
    'video_id': Required[int],
    'need_likes': NotRequired[bool],
    'start_comment_id': NotRequired[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc', 'interest']],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'comment_id': NotRequired[int],
    'thread_items_count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideoSearchDefaultParams = TypedDict('VkVideoSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'sort': NotRequired[Literal['0', '1', '2']],
    'content_type': NotRequired[Literal['all', 'video', 'clip', 'live', 'author']],
    'hd': NotRequired[bool],
    'duration': NotRequired[Literal['any', 'long', 'short']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideoSearchTextResponseParams = TypedDict('VkVideoSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'sort': NotRequired[Literal['0', '1', '2']],
    'content_type': NotRequired[Literal['all', 'video', 'clip', 'live', 'author']],
    'hd': NotRequired[bool],
    'duration': NotRequired[Literal['any', 'long', 'short']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideoSearchStreamParams = TypedDict('VkVideoSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'sort': NotRequired[Literal['0', '1', '2']],
    'content_type': NotRequired[Literal['all', 'video', 'clip', 'live', 'author']],
    'hd': NotRequired[bool],
    'duration': NotRequired[Literal['any', 'long', 'short']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideosDefaultParams = TypedDict('VkVideosDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'owner_id': NotRequired[int],
    'videos': NotRequired[str],
    'album_id': NotRequired[int],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'sort_album': NotRequired[Literal['0', '1']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideosTextResponseParams = TypedDict('VkVideosTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'owner_id': NotRequired[int],
    'videos': NotRequired[str],
    'album_id': NotRequired[int],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'sort_album': NotRequired[Literal['0', '1']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkVideosStreamParams = TypedDict('VkVideosStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'owner_id': NotRequired[int],
    'videos': NotRequired[str],
    'album_id': NotRequired[int],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'sort_album': NotRequired[Literal['0', '1']],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkWallDefaultParams = TypedDict('VkWallDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'owner_id': NotRequired[int],
    'domain': NotRequired[str],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'filter': NotRequired[Literal['owner', 'others', 'all']],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkWallTextResponseParams = TypedDict('VkWallTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'owner_id': NotRequired[int],
    'domain': NotRequired[str],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'filter': NotRequired[Literal['owner', 'others', 'all']],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkWallStreamParams = TypedDict('VkWallStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'owner_id': NotRequired[int],
    'domain': NotRequired[str],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'filter': NotRequired[Literal['owner', 'others', 'all']],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkWallCommentsDefaultParams = TypedDict('VkWallCommentsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'owner_id': Required[int],
    'post_id': Required[int],
    'need_likes': NotRequired[bool],
    'start_comment_id': NotRequired[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc', 'smart']],
    'preview_length': NotRequired[int],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'comment_id': NotRequired[int],
    'thread_items_count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkWallCommentsTextResponseParams = TypedDict('VkWallCommentsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'owner_id': Required[int],
    'post_id': Required[int],
    'need_likes': NotRequired[bool],
    'start_comment_id': NotRequired[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc', 'smart']],
    'preview_length': NotRequired[int],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'comment_id': NotRequired[int],
    'thread_items_count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkWallCommentsStreamParams = TypedDict('VkWallCommentsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'owner_id': Required[int],
    'post_id': Required[int],
    'need_likes': NotRequired[bool],
    'start_comment_id': NotRequired[int],
    'offset': NotRequired[int],
    'count': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc', 'smart']],
    'preview_length': NotRequired[int],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'comment_id': NotRequired[int],
    'thread_items_count': NotRequired[int],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkWallPostsDefaultParams = TypedDict('VkWallPostsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'posts': Required[str],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkWallPostsTextResponseParams = TypedDict('VkWallPostsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'posts': Required[str],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkWallPostsStreamParams = TypedDict('VkWallPostsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'posts': Required[str],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkWallSearchDefaultParams = TypedDict('VkWallSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'owner_id': NotRequired[int],
    'domain': NotRequired[str],
    'query': NotRequired[str],
    'owners_only': NotRequired[bool],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkWallSearchTextResponseParams = TypedDict('VkWallSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'owner_id': NotRequired[int],
    'domain': NotRequired[str],
    'query': NotRequired[str],
    'owners_only': NotRequired[bool],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)

VkWallSearchStreamParams = TypedDict('VkWallSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'owner_id': NotRequired[int],
    'domain': NotRequired[str],
    'query': NotRequired[str],
    'owners_only': NotRequired[bool],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'extended': NotRequired[bool],
    'fields': NotRequired[str],
    'lang': NotRequired[Literal['ru', 'uk', 'be', 'en', 'es', 'fi', 'de', 'it', 'pt', 'fr', 'kz', 'tr', 'ja', 'zh', 'ko', 'pl', 'ar', 'az', 'hy', 'ka', 'uz', 'ro', 'bg', 'sr', 'hr', 'cs', 'sk', 'el', 'nl', 'da', 'et', 'lv', 'lt', 'sv', 'no', 'tt', 'ba', 'cv', 'tk', 'sl', 'hu', 'he', 'fa', 'hi', 'id', 'ms', 'th', 'vi', 'sah', 'os']],
}, total=False)
