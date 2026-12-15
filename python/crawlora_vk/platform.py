"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class VKClient(CrawloraClient):
    """Synchronous VK API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-vk-python/0.1.0')
        super().__init__(*args, **kwargs)

    def apps(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-apps', params, response_type=response_type, timeout=timeout, headers=headers)

    def articles(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-articles', params, response_type=response_type, timeout=timeout, headers=headers)

    def board_comments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-board-comments', params, response_type=response_type, timeout=timeout, headers=headers)

    def board_topics(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-board-topics', params, response_type=response_type, timeout=timeout, headers=headers)

    def catalog_section(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-catalog-section', params, response_type=response_type, timeout=timeout, headers=headers)

    def cities(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-cities', params, response_type=response_type, timeout=timeout, headers=headers)

    def cities_by_id(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-cities-by-id', params, response_type=response_type, timeout=timeout, headers=headers)

    def clips(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-clips', params, response_type=response_type, timeout=timeout, headers=headers)

    def countries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-countries', params, response_type=response_type, timeout=timeout, headers=headers)

    def group_addresses(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-group-addresses', params, response_type=response_type, timeout=timeout, headers=headers)

    def group_members(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-group-members', params, response_type=response_type, timeout=timeout, headers=headers)

    def group_online_status(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-group-online-status', params, response_type=response_type, timeout=timeout, headers=headers)

    def groups(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-groups', params, response_type=response_type, timeout=timeout, headers=headers)

    def market(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-market', params, response_type=response_type, timeout=timeout, headers=headers)

    def market_albums(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-market-albums', params, response_type=response_type, timeout=timeout, headers=headers)

    def market_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-market-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def market_comments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-market-comments', params, response_type=response_type, timeout=timeout, headers=headers)

    def market_items(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-market-items', params, response_type=response_type, timeout=timeout, headers=headers)

    def music_artist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-music-artist', params, response_type=response_type, timeout=timeout, headers=headers)

    def music_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-music-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    def music_curator(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-music-curator', params, response_type=response_type, timeout=timeout, headers=headers)

    def music_playlist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-music-playlist', params, response_type=response_type, timeout=timeout, headers=headers)

    def music_queue(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-music-queue', params, response_type=response_type, timeout=timeout, headers=headers)

    def music_tracks(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-music-tracks', params, response_type=response_type, timeout=timeout, headers=headers)

    def photos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-photos', params, response_type=response_type, timeout=timeout, headers=headers)

    def photos_all(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-photos-all', params, response_type=response_type, timeout=timeout, headers=headers)

    def podcast_episodes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-podcast-episodes', params, response_type=response_type, timeout=timeout, headers=headers)

    def resolve(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-resolve', params, response_type=response_type, timeout=timeout, headers=headers)

    def schools(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-schools', params, response_type=response_type, timeout=timeout, headers=headers)

    def status(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-status', params, response_type=response_type, timeout=timeout, headers=headers)

    def universities(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-universities', params, response_type=response_type, timeout=timeout, headers=headers)

    def user_followers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-user-followers', params, response_type=response_type, timeout=timeout, headers=headers)

    def user_friends(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-user-friends', params, response_type=response_type, timeout=timeout, headers=headers)

    def user_gifts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-user-gifts', params, response_type=response_type, timeout=timeout, headers=headers)

    def user_groups(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-user-groups', params, response_type=response_type, timeout=timeout, headers=headers)

    def user_subscriptions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-user-subscriptions', params, response_type=response_type, timeout=timeout, headers=headers)

    def users(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-users', params, response_type=response_type, timeout=timeout, headers=headers)

    def video_album(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-video-album', params, response_type=response_type, timeout=timeout, headers=headers)

    def video_albums(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-video-albums', params, response_type=response_type, timeout=timeout, headers=headers)

    def video_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-video-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    def video_comments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-video-comments', params, response_type=response_type, timeout=timeout, headers=headers)

    def video_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-video-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def videos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-videos', params, response_type=response_type, timeout=timeout, headers=headers)

    def wall(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-wall', params, response_type=response_type, timeout=timeout, headers=headers)

    def wall_comments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-wall-comments', params, response_type=response_type, timeout=timeout, headers=headers)

    def wall_posts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-wall-posts', params, response_type=response_type, timeout=timeout, headers=headers)

    def wall_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('vk-wall-search', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncVKClient(AsyncCrawloraClient):
    """Asynchronous VK API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-vk-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def apps(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-apps', params, response_type=response_type, timeout=timeout, headers=headers)

    async def articles(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-articles', params, response_type=response_type, timeout=timeout, headers=headers)

    async def board_comments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-board-comments', params, response_type=response_type, timeout=timeout, headers=headers)

    async def board_topics(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-board-topics', params, response_type=response_type, timeout=timeout, headers=headers)

    async def catalog_section(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-catalog-section', params, response_type=response_type, timeout=timeout, headers=headers)

    async def cities(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-cities', params, response_type=response_type, timeout=timeout, headers=headers)

    async def cities_by_id(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-cities-by-id', params, response_type=response_type, timeout=timeout, headers=headers)

    async def clips(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-clips', params, response_type=response_type, timeout=timeout, headers=headers)

    async def countries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-countries', params, response_type=response_type, timeout=timeout, headers=headers)

    async def group_addresses(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-group-addresses', params, response_type=response_type, timeout=timeout, headers=headers)

    async def group_members(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-group-members', params, response_type=response_type, timeout=timeout, headers=headers)

    async def group_online_status(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-group-online-status', params, response_type=response_type, timeout=timeout, headers=headers)

    async def groups(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-groups', params, response_type=response_type, timeout=timeout, headers=headers)

    async def market(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-market', params, response_type=response_type, timeout=timeout, headers=headers)

    async def market_albums(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-market-albums', params, response_type=response_type, timeout=timeout, headers=headers)

    async def market_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-market-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def market_comments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-market-comments', params, response_type=response_type, timeout=timeout, headers=headers)

    async def market_items(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-market-items', params, response_type=response_type, timeout=timeout, headers=headers)

    async def music_artist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-music-artist', params, response_type=response_type, timeout=timeout, headers=headers)

    async def music_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-music-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    async def music_curator(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-music-curator', params, response_type=response_type, timeout=timeout, headers=headers)

    async def music_playlist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-music-playlist', params, response_type=response_type, timeout=timeout, headers=headers)

    async def music_queue(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-music-queue', params, response_type=response_type, timeout=timeout, headers=headers)

    async def music_tracks(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-music-tracks', params, response_type=response_type, timeout=timeout, headers=headers)

    async def photos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-photos', params, response_type=response_type, timeout=timeout, headers=headers)

    async def photos_all(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-photos-all', params, response_type=response_type, timeout=timeout, headers=headers)

    async def podcast_episodes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-podcast-episodes', params, response_type=response_type, timeout=timeout, headers=headers)

    async def resolve(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-resolve', params, response_type=response_type, timeout=timeout, headers=headers)

    async def schools(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-schools', params, response_type=response_type, timeout=timeout, headers=headers)

    async def status(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-status', params, response_type=response_type, timeout=timeout, headers=headers)

    async def universities(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-universities', params, response_type=response_type, timeout=timeout, headers=headers)

    async def user_followers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-user-followers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def user_friends(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-user-friends', params, response_type=response_type, timeout=timeout, headers=headers)

    async def user_gifts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-user-gifts', params, response_type=response_type, timeout=timeout, headers=headers)

    async def user_groups(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-user-groups', params, response_type=response_type, timeout=timeout, headers=headers)

    async def user_subscriptions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-user-subscriptions', params, response_type=response_type, timeout=timeout, headers=headers)

    async def users(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-users', params, response_type=response_type, timeout=timeout, headers=headers)

    async def video_album(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-video-album', params, response_type=response_type, timeout=timeout, headers=headers)

    async def video_albums(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-video-albums', params, response_type=response_type, timeout=timeout, headers=headers)

    async def video_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-video-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    async def video_comments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-video-comments', params, response_type=response_type, timeout=timeout, headers=headers)

    async def video_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-video-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def videos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-videos', params, response_type=response_type, timeout=timeout, headers=headers)

    async def wall(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-wall', params, response_type=response_type, timeout=timeout, headers=headers)

    async def wall_comments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-wall-comments', params, response_type=response_type, timeout=timeout, headers=headers)

    async def wall_posts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-wall-posts', params, response_type=response_type, timeout=timeout, headers=headers)

    async def wall_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('vk-wall-search', params, response_type=response_type, timeout=timeout, headers=headers)
