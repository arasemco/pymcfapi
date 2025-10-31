from typing import ClassVar, Optional

import attrs
import requests

from src import config
from src.schemas.contents import ModsSearchSortField, ModLoaderType, SortOrder
from src.schemas.data import GetModsByIdsListRequestBody, GetFeaturedModsRequestBody, GetModFilesRequestBody, \
    GetFingerprintMatchesRequestBody, GetFuzzyMatchesRequestBody
from src.schemas.response import GetGamesResponse, GetVersionsResponseV1, GetVersionTypesResponse, \
    GetVersionsResponseV2, GetGameResponse, GetCategoriesResponse, SearchModsResponse, GetModResponse, GetModsResponse, \
    GetFeaturedModsResponse, StringResponse, GetModFilesResponse, GetFilesResponse, GetModFileResponse, \
    GetFingerprintMatchesResponse, GetFingerprintsFuzzyMatchesResponse, ApiResponseOfListOfMinecraftGameVersion, \
    ApiResponseOfMinecraftGameVersion, ApiResponseOfListOfMinecraftModLoaderIndex, \
    ApiResponseOfMinecraftModLoaderVersion


class BaseAPI:
    BASE_URL: ClassVar[str] = "https://api.curseforge.com"
    session: requests.Session

    def __init__(self, session: requests.Session):
        self.session = session

    def request(self, url: str, params: Optional[dict] = None, method="GET", **kwargs):
        if params:
            params = {k: v for k, v in params.items() if v is not None}
        response = self.session.request(method=method, url=f"{self.BASE_URL}{url}", params=params, **kwargs)
        response.raise_for_status()
        return response.json()


class Games(BaseAPI):
    def get_games(self, index: Optional[bool] = None, page_size: Optional[int] = None) -> GetGamesResponse:
        response = self.request(url="/v1/games", params={"index": index, "pageSize": page_size})
        return GetGamesResponse(**response)

    def get_game(self, game_id: int) -> GetGameResponse:
        response = self.request(url=f"/v1/games/{game_id}")
        return GetGameResponse(**response)

    def get_versions(self, game_id: int) -> GetVersionsResponseV1:
        response = self.request(url=f"/v1/games/{game_id}/versions")
        return GetVersionsResponseV1(**response)

    def get_version_types(self, game_id: int) -> GetVersionTypesResponse:
        response = self.request(url=f"/v1/games/{game_id}/version-types")
        return GetVersionTypesResponse(**response)

    def get_versions_v2(self, game_id: int) -> GetVersionsResponseV2:
        response = self.request(url=f"/v2/games/{game_id}/versions")
        return GetVersionsResponseV2(**response)


class Categories(BaseAPI):
    def get_categories(
            self,
            game_id: int,
            class_id: Optional[int] = None,
            classes_only: Optional[bool] = None
    ) -> GetCategoriesResponse:
        response = self.request(
            url="/v1/categories",
            params={
                "gameId": game_id,
                "classId": class_id,
                "classesOnly": classes_only
            }
        )
        return GetCategoriesResponse(**response)


class Mods(BaseAPI):
    def search_mods(
            self,
            game_id: int,
            class_id: Optional[int] = None,
            category_id: Optional[int] = None,
            category_ids: Optional[str] = None,
            game_version: Optional[str] = None,
            game_versions: Optional[str] = None,
            search_filter: Optional[str] = None,
            sort_field: Optional[ModsSearchSortField] = None,
            sort_order: Optional[SortOrder] = None,
            mod_loader_type: Optional[ModLoaderType] = None,
            mod_loader_types: Optional[str] = None,
            game_version_type_id: Optional[int] = None,
            author_id: Optional[int] = None,
            primary_author_id: Optional[int] = None,
            slug: Optional[str] = None,
            index: Optional[int] = None,
            page_size: Optional[int] = None
    ) -> SearchModsResponse:
        response = self.request(
            url="/v1/mods/search",
            params={
                "gameId": game_id,
                "classId": class_id,
                "categoryId": category_id,
                "categoryIds": category_ids,
                "gameVersion": game_version,
                "gameVersions": game_versions,
                "searchFilter": search_filter,
                "sortField": sort_field,
                "sortOrder": sort_order,
                "modLoaderType": mod_loader_type,
                "modLoaderTypes": mod_loader_types,
                "gameVersionTypeId": game_version_type_id,
                "authorId": author_id,
                "primaryAuthorId": primary_author_id,
                "slug": slug,
                "index": index,
                "pageSize": page_size,
            }
        )
        return SearchModsResponse(**response)

    def get_mod(self, mod_id: int) -> GetModResponse:
        response = self.request(url=f"/v1/mods/{mod_id}")
        return GetModResponse(**response)

    def get_mods(self, body: GetModsByIdsListRequestBody) -> GetModsResponse:
        response = self.request(url="/v1/mods", method="POST", json=body.to_dict())
        return GetModsResponse(**response)

    def get_featured_mods(self, body: GetFeaturedModsRequestBody) -> GetFeaturedModsResponse:
        response = self.request(url="/v1/mods/featured", method="POST", json=body.to_dict())
        return GetFeaturedModsResponse(**response)

    def get_mod_description(
            self,
            mod_id: int,
            raw: Optional[bool] = None,
            stripped: Optional[bool] = None,
            markup: Optional[bool] = None
    ) -> StringResponse:
        response = self.request(
            url=f"/v1/mods/{mod_id}/description",
            params={"raw": raw, "stripped": stripped, "markup": markup}
        )
        return StringResponse(**response)


class Files(BaseAPI):
    def get_mod_file(self, mod_id: int, file_id: int) -> GetModFileResponse:
        response = self.request(url=f"/v1/mods/{mod_id}/files/{file_id}")
        return GetModFileResponse(**response)

    def get_mod_files(
        self,
        mod_id: int,
        game_version: Optional[str] = None,
        mod_loader_type: Optional[ModLoaderType] = None,
        game_version_type_id: Optional[int] = None,
        index: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> GetModFilesResponse:
        response = self.request(
            url=f"/v1/mods/{mod_id}/files",
            params={
                "gameVersion": game_version,
                "modLoaderType": mod_loader_type,
                "gameVersionTypeId": game_version_type_id,
                "index": index,
                "pageSize": page_size,
            },
        )
        return GetModFilesResponse(**response)

    def get_files(self, body: GetModFilesRequestBody) -> GetFilesResponse:
        response = self.request(url="/v1/mods/files", method="POST", json=body.to_dict())
        return GetFilesResponse(**response)

    def get_mod_file_changelog(self, mod_id: int, file_id: int) -> StringResponse:
        response = self.request(url=f"/v1/mods/{mod_id}/files/{file_id}/changelog")
        return StringResponse(**response)

    def get_mod_file_download_url(self, mod_id: int, file_id: int) -> StringResponse:
        response = self.request(url=f"/v1/mods/{mod_id}/files/{file_id}/download-url")
        return StringResponse(**response)


class Fingerprints(BaseAPI):
    def get_fingerprints_matches_by_game_id(
        self, game_id: int, body: GetFingerprintMatchesRequestBody
    ) -> GetFingerprintMatchesResponse:
        response = self.request(
            url=f"/v1/fingerprints/{game_id}",
            method="POST",
            json=body.to_dict(),
        )
        return GetFingerprintMatchesResponse(**response)

    def get_fingerprints_matches(
        self, body: GetFingerprintMatchesRequestBody
    ) -> GetFingerprintMatchesResponse:
        response = self.request(
            url="/v1/fingerprints",
            method="POST",
            json=body.to_dict(),
        )
        return GetFingerprintMatchesResponse(**response)

    def get_fingerprints_fuzzy_matches_by_game_id(
        self, game_id: int, body: GetFuzzyMatchesRequestBody
    ) -> GetFingerprintsFuzzyMatchesResponse:
        response = self.request(
            url=f"/v1/fingerprints/fuzzy/{game_id}",
            method="POST",
            json=body.to_dict(),
        )
        return GetFingerprintsFuzzyMatchesResponse(**response)

    def get_fingerprints_fuzzy_matches(
        self, body: GetFuzzyMatchesRequestBody
    ) -> GetFingerprintsFuzzyMatchesResponse:
        response = self.request(
            url="/v1/fingerprints/fuzzy",
            method="POST",
            json=body.to_dict(),
        )
        return GetFingerprintsFuzzyMatchesResponse(**response)


class Minecraft(BaseAPI):
    def get_minecraft_versions(
        self, sort_descending: Optional[bool] = None
    ) -> ApiResponseOfListOfMinecraftGameVersion:
        response = self.request(
            url="/v1/minecraft/version",
            params={"sortDescending": sort_descending},
        )
        return ApiResponseOfListOfMinecraftGameVersion(**response)

    def get_specific_minecraft_version(
        self, game_version_string: str
    ) -> ApiResponseOfMinecraftGameVersion:
        response = self.request(url=f"/v1/minecraft/version/{game_version_string}")
        return ApiResponseOfMinecraftGameVersion(**response)

    def get_minecraft_mod_loaders(
        self, version: Optional[str] = None, include_all: Optional[bool] = None
    ) -> ApiResponseOfListOfMinecraftModLoaderIndex:
        response = self.request(
            url="/v1/minecraft/modloader",
            params={"version": version, "includeAll": include_all},
        )
        return ApiResponseOfListOfMinecraftModLoaderIndex(**response)

    def get_specific_minecraft_mod_loader(
        self, mod_loader_name: str
    ) -> ApiResponseOfMinecraftModLoaderVersion:
        response = self.request(url=f"/v1/minecraft/modloader/{mod_loader_name}")
        return ApiResponseOfMinecraftModLoaderVersion(**response)


class CurseForgeAPI:
    def __init__(self, api_key: str):
        self.session = requests.Session()
        self.session.headers.update({
            "x-api-key": api_key,
            "Accept": "application/json",
            "Content-Type": "application/json",
            "user-agent": "arasemco/curseforge",
        })

        self.games = Games(session=self.session)
        self.categories = Categories(session=self.session)
        self.mods = Mods(session=self.session)
        self.files = Files(session=self.session)
        self.fingerprints = Fingerprints(session=self.session)
        self.minecraft = Minecraft(session=self.session)


def demo():
    cf = CurseForgeAPI(config.api_key)

    # games = cf.games.get_game(432)
    # print(games)

    # data = cf.games.get_games()
    # print(data)

    # data = cf.categories.get_categories(432)
    # print(data.data[0])

    mod = cf.mods.get_mod(238222).data
    for mod_version in mod.latestFilesIndexes:
        if mod_version.modLoader != ModLoaderType.Forge:
            continue
        print(mod.slug, mod_version.gameVersion)


if __name__ == '__main__':
    demo()
