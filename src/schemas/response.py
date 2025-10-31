from typing import List

from attrs import define, field

from src.schemas.base import BaseModel
from src.schemas.data import Mod, Category, File, FingerprintsMatchesResult, FingerprintFuzzyMatchResult, Game, \
    Pagination, GameVersionType, GameVersionsByType2, GameVersionsByType, MinecraftModLoaderVersion, \
    MinecraftGameVersion, MinecraftModLoaderIndex


@define
class ApiResponseOfListOfMinecraftGameVersion(BaseModel):
    data: List[MinecraftGameVersion] = field(converter=lambda v: [MinecraftGameVersion(**x) for x in v],
                                             metadata={"Description": "The response data"})


@define
class ApiResponseOfListOfMinecraftModLoaderIndex(BaseModel):
    data: List[MinecraftModLoaderIndex] = field(converter=lambda v: [MinecraftModLoaderIndex(**x) for x in v],
                                                metadata={"Description": "The response data"})


@define
class ApiResponseOfMinecraftGameVersion(BaseModel):
    data: MinecraftGameVersion = field(converter=lambda x: MinecraftGameVersion(**x),
                                       metadata={"Description": "The response data"})


@define
class ApiResponseOfMinecraftModLoaderVersion(BaseModel):
    data: MinecraftModLoaderVersion = field(converter=lambda x: MinecraftModLoaderVersion(**x),
                                            metadata={"Description": "The response data"})


@define
class FeaturedModsResponse(BaseModel):
    featured: List[Mod] = field(converter=lambda v: [Mod(**x) for x in v], metadata={"Description": "none"})
    popular: List[Mod] = field(converter=lambda v: [Mod(**x) for x in v], metadata={"Description": "none"})
    recentlyUpdated: List[Mod] = field(converter=lambda v: [Mod(**x) for x in v], metadata={"Description": "none"})


@define
class GetCategoriesResponse(BaseModel):
    data: List[Category] = field(converter=lambda v: [Category(**x) for x in v],
                                 metadata={"Description": "The response data"})


@define
class GetFeaturedModsResponse(BaseModel):
    data: FeaturedModsResponse = field(converter=lambda x: FeaturedModsResponse(**x),
                                       metadata={"Description": "The response data"})


@define
class GetFilesResponse(BaseModel):
    data: List[File] = field(converter=lambda v: [File(**x) for x in v], metadata={"Description": "The response data"})


@define
class GetFingerprintMatchesResponse(BaseModel):
    data: FingerprintsMatchesResult = field(converter=lambda x: FingerprintsMatchesResult(**x),
                                            metadata={"Description": "The response data"})


@define
class GetFingerprintsFuzzyMatchesResponse(BaseModel):
    data: FingerprintFuzzyMatchResult = field(converter=lambda x: FingerprintFuzzyMatchResult(**x),
                                              metadata={"Description": "The response data"})


@define
class GetGameResponse(BaseModel):
    data: Game = field(converter=lambda x: Game(**x), metadata={"Description": "The response data"})


@define
class GetGamesResponse(BaseModel):
    data: List[Game] = field(converter=lambda v: [Game(**x) for x in v], metadata={"Description": "The response data"})
    pagination: Pagination = field(converter=lambda x: Pagination(**x),
                                   metadata={"Description": "The response pagination information"})


@define
class GetModFileResponse(BaseModel):
    data: File = field(converter=lambda x: File(**x), metadata={"Description": "The response data"})


@define
class GetModFilesResponse(BaseModel):
    data: List[File] = field(converter=lambda v: [File(**x) for x in v], metadata={"Description": "The response data"})
    pagination: Pagination = field(converter=lambda x: Pagination(**x),
                                   metadata={"Description": "The response pagination information"})


@define
class GetModResponse(BaseModel):
    data: Mod = field(converter=lambda x: Mod(**x), metadata={"Description": "The response data"})


@define
class GetModsResponse(BaseModel):
    data: List[Mod] = field(converter=lambda v: [Mod(**x) for x in v], metadata={"Description": "The response data"})


@define
class GetVersionTypesResponse(BaseModel):
    data: List[GameVersionType] = field(converter=lambda v: [GameVersionType(**x) for x in v],
                                        metadata={"Description": "The response data"})


@define
class GetVersionsResponseV1(BaseModel):
    data: List[GameVersionsByType] = field(converter=lambda v: [GameVersionsByType(**x) for x in v],
                                           metadata={"Description": "The response data"})


@define
class GetVersionsResponseV2(BaseModel):
    data: List[GameVersionsByType2] = field(converter=lambda v: [GameVersionsByType2(**x) for x in v],
                                            metadata={"Description": "The response data"})


@define
class SearchModsResponse(BaseModel):
    data: List[Mod] = field(converter=lambda v: [Mod(**x) for x in v], metadata={"Description": "The response data"})
    pagination: Pagination = field(converter=lambda x: Pagination(**x),
                                   metadata={"Description": "The response pagination information"})


@define
class StringResponse(BaseModel):
    data: str = field(metadata={"Description": "The response data"})
