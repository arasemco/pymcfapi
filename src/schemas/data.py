from typing import List, Optional, Any

from attrs import define, field

from src.schemas.base import BaseModel
from src.schemas.contents import FileReleaseType, FileStatus, FileRelationType, HashAlgo, ModLoaderType, CoreStatus, \
    CoreApiStatus, GameVersionTypeStatus, GameVersionStatus, ModLoaderInstallMethod, ModStatus


@define
class Category(BaseModel):
    id: int = field(metadata={"Description": "The category id"})
    gameId: int = field(metadata={"Description": "The game id related to the category"})
    name: str = field(metadata={"Description": "Category name"})
    slug: str = field(metadata={"Description": "The category slug as it appear in the URL"})
    url: str = field(metadata={"Description": "The category URL"})
    iconUrl: str = field(metadata={"Description": "URL for the category icon"})
    dateModified: str = field(metadata={"Description": "Last modified date of the category"})
    isClass: bool = field(default=None, metadata={"Description": "A top level category for other categories"})
    classId: int = field(default=None, metadata={
        "Description": "The class id of the category, meaning - the class of which this category is under"})
    parentCategoryId: int = field(default=None, metadata={"Description": "The parent category for this category"})
    displayIndex: int = field(default=None, metadata={"Description": "The display index for this category"})


@define
class FileModule(BaseModel):
    name: str = field(metadata={"Description": "none"})
    fingerprint: int = field(metadata={"Description": "none"})


@define
class FileHash(BaseModel):
    value: str = field(metadata={"Description": "none"})
    algo: HashAlgo = field(converter=HashAlgo, metadata={"Description": "1 = Sha1, 2 = Md5"})


@define
class SortableGameVersion(BaseModel):
    gameVersionName: str = field(metadata={"Description": "Original version name (e.g. 1.5b)"})
    gameVersionPadded: str = field(metadata={"Description": "Used for sorting (e.g. 0000000001.0000000005)"})
    gameVersion: str = field(metadata={"Description": "game version clean name (e.g. 1.5)"})
    gameVersionReleaseDate: str = field(metadata={"Description": "Game version release date"})
    gameVersionTypeId: Optional[int] = field(default=None, metadata={"Description": "Game version type id"})


@define
class FileDependency(BaseModel):
    modId: int = field(metadata={"Description": "none"})
    relationType: FileRelationType = field(converter=FileRelationType, metadata={"Description": "File relation type"})


@define(kw_only=True)
class File(BaseModel):
    id: int = field(metadata={"Description": "The file id"})
    gameId: int = field(metadata={"Description": "The game id related to the mod that this file belongs to"})
    modId: int = field(metadata={"Description": "The mod id"})
    isAvailable: bool = field(metadata={"Description": "Whether the file is available to download"})
    displayName: str = field(metadata={"Description": "Display name of the file"})
    fileName: str = field(metadata={"Description": "Exact file name"})
    releaseType: FileReleaseType = field(converter=FileReleaseType, metadata={"Description": "The file release type"})
    fileStatus: FileStatus = field(converter=FileStatus, metadata={"Description": "Status of the file"})
    hashes: List[FileHash] = field(converter=lambda v: [FileHash(**x) for x in v],
                                   metadata={"Description": "The file hash (i.e. md5 or sha1)"})
    fileDate: str = field(metadata={"Description": "The file timestamp"})
    fileLength: int = field(metadata={"Description": "The file length in bytes"})
    downloadCount: int = field(metadata={"Description": "The number of downloads for the file"})
    fileSizeOnDisk: Optional[int] = field(default=None, metadata={"Description": "The file's size on disk"})
    downloadUrl: str = field(metadata={"Description": "The file download URL"})
    gameVersions: List[str] = field(metadata={"Description": "List of game versions this file is relevant for"})
    sortableGameVersions: List[SortableGameVersion] = field(converter=lambda v: [SortableGameVersion(**x) for x in v],
                                                            metadata={
                                                                "Description": "Metadata used for sorting by game versions"})
    dependencies: List[FileDependency] = field(converter=lambda v: [FileDependency(**x) for x in v],
                                               metadata={"Description": "List of dependencies files"})
    exposeAsAlternative: Optional[bool] = field(default=None, metadata={"Description": "none"})
    parentProjectFileId: Optional[int] = field(default=None, metadata={"Description": "none"})
    alternateFileId: Optional[int] = field(default=None, metadata={"Description": "none"})
    isServerPack: Optional[bool] = field(default=None, metadata={"Description": "none"})
    serverPackFileId: Optional[int] = field(default=None, metadata={"Description": "none"})
    isEarlyAccessContent: Optional[bool] = field(default=None, metadata={"Description": "none"})
    earlyAccessEndDate: Optional[str] = field(default=None, metadata={"Description": "none"})
    fileFingerprint: int = field(metadata={"Description": "none"})
    modules: List[FileModule] = field(converter=lambda v: [FileModule(**x) for x in v],
                                      metadata={"Description": "none"})


@define(kw_only=True)
class FileIndex(BaseModel):
    gameVersion: str = field(metadata={"Description": "none"})
    fileId: int = field(metadata={"Description": "none"})
    filename: str = field(metadata={"Description": "none"})
    releaseType: FileReleaseType = field(converter=FileReleaseType,
                                         metadata={"Description": "1 = Release, 2 = Beta, 3 = Alpha"})
    gameVersionTypeId: Optional[int] = field(default=None, metadata={"Description": "none"})
    modLoader: ModLoaderType = field(default=ModLoaderType.Any, converter=ModLoaderType, metadata={
        "Description": "0 = Any, 1 = Forge, 2 = Cauldron, 3 = LiteLoader, 4 = Fabric, 5 = Quilt, 6 = NeoForge"})


@define
class FingerprintFuzzyMatch(BaseModel):
    id: int = field(metadata={"Description": "none"})
    file: File = field(converter=lambda x: File(**x), metadata={"Description": "none"})
    latestFiles: List[File] = field(converter=lambda v: [File(**x) for x in v], metadata={"Description": "none"})
    fingerprints: List[int] = field(metadata={"Description": "none"})


@define
class FingerprintFuzzyMatchResult(BaseModel):
    fuzzyMatches: List[FingerprintFuzzyMatch] = field(converter=lambda v: [FingerprintFuzzyMatch(**x) for x in v],
                                                      metadata={"Description": "none"})


@define
class FingerprintMatch(BaseModel):
    id: int = field(metadata={"Description": "none"})
    file: File = field(converter=lambda x: File(**x), metadata={"Description": "none"})
    latestFiles: List[File] = field(converter=lambda v: [File(**x) for x in v], metadata={"Description": "none"})


@define
class FingerprintsMatchesResult(BaseModel):
    isCacheBuilt: bool = field(metadata={"Description": "none"})
    exactMatches: List[FingerprintMatch] = field(converter=lambda v: [FingerprintMatch(**x) for x in v],
                                                 metadata={"Description": "none"})
    exactFingerprints: List[int] = field(metadata={"Description": "none"})
    partialMatches: List[FingerprintMatch] = field(converter=lambda v: [FingerprintMatch(**x) for x in v],
                                                   metadata={"Description": "none"})
    partialMatchFingerprints: dict = field(metadata={"Description": "object with additionalProperties [integer]"})
    installedFingerprints: List[int] = field(metadata={"Description": "none"})
    unmatchedFingerprints: List[int] = field(metadata={"Description": "none"})


@define
class FolderFingerprint(BaseModel):
    foldername: str = field(metadata={"Description": "none"})
    fingerprints: List[int] = field(metadata={"Description": "none"})


@define
class GameAssets(BaseModel):
    iconUrl: str = field(metadata={"Description": "none"})
    tileUrl: str = field(metadata={"Description": "none"})
    coverUrl: str = field(metadata={"Description": "none"})


@define
class Game(BaseModel):
    id: int = field(metadata={"Description": "none"})
    name: str = field(metadata={"Description": "none"})
    slug: str = field(metadata={"Description": "none"})
    dateModified: str = field(metadata={"Description": "none"})
    assets: GameAssets = field(converter=lambda x: GameAssets(**x), metadata={"Description": "none"})
    status: CoreStatus = field(converter=CoreStatus, metadata={
        "Description": "1 = Draft, 2 = Test, 3 = PendingReview, 4 = Rejected, 5 = Approved, 6 = Live"})
    apiStatus: CoreApiStatus = field(converter=CoreApiStatus, metadata={"Description": "1 = Private, 2 = Public"})


@define
class GameVersion(BaseModel):
    id: int = field(metadata={"Description": "none"})
    slug: str = field(metadata={"Description": "none"})
    name: str = field(metadata={"Description": "none"})


@define
class GameVersionsByType(BaseModel):
    type: int = field(metadata={"Description": "none"})
    versions: List[str] = field(metadata={"Description": "none"})


@define
class GameVersionsByType2(BaseModel):
    type: int = field(metadata={"Description": "none"})
    versions: List[GameVersion] = field(converter=lambda v: [GameVersion(**x) for x in v],
                                        metadata={"Description": "none"})


@define
class GameVersionType(BaseModel):
    id: int = field(metadata={"Description": "none"})
    gameId: int = field(metadata={"Description": "none"})
    name: str = field(metadata={"Description": "none"})
    slug: str = field(metadata={"Description": "none"})
    isSyncable: bool = field(metadata={"Description": "none"})
    status: GameVersionTypeStatus = field(converter=GameVersionTypeStatus,
                                          metadata={"Description": "1 = Normal, 2 = Deleted"})


@define
class GetFeaturedModsRequestBody(BaseModel):
    gameId: int = field(metadata={"Description": "none"})
    excludedModIds: List[int] = field(metadata={"Description": "none"})
    gameVersionTypeId: Optional[int] = field(default=None, metadata={"Description": "none"})


@define
class GetFingerprintMatchesRequestBody(BaseModel):
    fingerprints: List[int] = field(metadata={"Description": "none"})


@define
class GetFuzzyMatchesRequestBody(BaseModel):
    gameId: int = field(metadata={"Description": "none"})
    fingerprints: List[FolderFingerprint] = field(converter=lambda v: [FolderFingerprint(**x) for x in v],
                                                  metadata={"Description": "none"})


@define
class GetModFilesRequestBody(BaseModel):
    fileIds: List[int] = field(metadata={"Description": "none"})


@define
class GetModsByIdsListRequestBody(BaseModel):
    modIds: List[int] = field(metadata={"Description": "none"})
    filterPcOnly: Optional[bool] = field(default=None, metadata={"Description": "none"})


@define
class MinecraftGameVersion(BaseModel):
    id: int = field(metadata={"Description": "none"})
    gameVersionId: int = field(metadata={"Description": "none"})
    versionString: str = field(metadata={"Description": "none"})
    jarDownloadUrl: str = field(metadata={"Description": "none"})
    jsonDownloadUrl: str = field(metadata={"Description": "none"})
    approved: bool = field(metadata={"Description": "none"})
    dateModified: str = field(metadata={"Description": "none"})
    gameVersionTypeId: int = field(metadata={"Description": "none"})
    gameVersionStatus: GameVersionStatus = field(converter=GameVersionStatus,
                                                 metadata={"Description": "1 = Approved, 2 = Deleted, 3 = New"})
    gameVersionTypeStatus: GameVersionTypeStatus = field(converter=GameVersionTypeStatus,
                                                         metadata={"Description": "1 = Normal, 2 = Deleted"})


@define
class MinecraftModLoaderIndex(BaseModel):
    name: str = field(metadata={"Description": "none"})
    gameVersion: str = field(metadata={"Description": "none"})
    latest: bool = field(metadata={"Description": "none"})
    recommended: bool = field(metadata={"Description": "none"})
    dateModified: str = field(metadata={"Description": "none"})
    type: ModLoaderType = field(converter=ModLoaderType, metadata={
        "Description": "0 = Any, 1 = Forge, 2 = Cauldron, 3 = LiteLoader, 4 = Fabric, 5 = Quilt, 6 = NeoForge"})


@define
class MinecraftModLoaderVersion(BaseModel):
    id: int = field(metadata={"Description": "none"})
    gameVersionId: int = field(metadata={"Description": "none"})
    minecraftGameVersionId: int = field(metadata={"Description": "none"})
    forgeVersion: str = field(metadata={"Description": "none"})
    name: str = field(metadata={"Description": "none"})
    type: ModLoaderType = field(converter=ModLoaderType, metadata={
        "Description": "0 = Any, 1 = Forge, 2 = Cauldron, 3 = LiteLoader, 4 = Fabric, 5 = Quilt, 6 = NeoForge"})
    downloadUrl: str = field(metadata={"Description": "none"})
    filename: str = field(metadata={"Description": "none"})
    installMethod: ModLoaderInstallMethod = field(converter=ModLoaderInstallMethod, metadata={
        "Description": "1 = ForgeInstaller, 2 = ForgeJarInstall, 3 = ForgeInstaller_v2, 4 = FabricInstaller, 5 = QuiltInstaller, 6 = NeoForgeInstaller"})
    latest: bool = field(metadata={"Description": "none"})
    recommended: bool = field(metadata={"Description": "none"})
    approved: bool = field(metadata={"Description": "none"})
    dateModified: str = field(metadata={"Description": "none"})
    mavenVersionString: str = field(metadata={"Description": "none"})
    versionJson: str = field(metadata={"Description": "none"})
    librariesInstallLocation: str = field(metadata={"Description": "none"})
    minecraftVersion: str = field(metadata={"Description": "none"})
    additionalFilesJson: str = field(metadata={"Description": "none"})
    modLoaderGameVersionId: int = field(metadata={"Description": "none"})
    modLoaderGameVersionTypeId: int = field(metadata={"Description": "none"})
    modLoaderGameVersionStatus: GameVersionStatus = field(converter=GameVersionStatus, metadata={
        "Description": "1 = Approved, 2 = Deleted, 3 = New"})
    modLoaderGameVersionTypeStatus: GameVersionTypeStatus = field(converter=GameVersionTypeStatus,
                                                                  metadata={"Description": "1 = Normal, 2 = Deleted"})
    mcGameVersionId: int = field(metadata={"Description": "none"})
    mcGameVersionTypeId: int = field(metadata={"Description": "none"})
    mcGameVersionStatus: GameVersionStatus = field(converter=GameVersionStatus,
                                                   metadata={"Description": "1 = Approved, 2 = Deleted, 3 = New"})
    mcGameVersionTypeStatus: GameVersionTypeStatus = field(converter=GameVersionTypeStatus,
                                                           metadata={"Description": "1 = Normal, 2 = Deleted"})
    installProfileJson: str = field(metadata={"Description": "none"})


@define
class ModLinks(BaseModel):
    websiteUrl: str = field(metadata={"Description": "none"})
    wikiUrl: str = field(metadata={"Description": "none"})
    issuesUrl: str = field(metadata={"Description": "none"})
    sourceUrl: str = field(metadata={"Description": "none"})


@define
class ModAuthor(BaseModel):
    id: int = field(metadata={"Description": "none"})
    name: str = field(metadata={"Description": "none"})
    url: str = field(metadata={"Description": "none"})
    avatarUrl: Optional[str] = field(default=None, metadata={"Description": "none"})


@define
class ModAsset(BaseModel):
    id: int = field(metadata={"Description": "none"})
    modId: int = field(metadata={"Description": "none"})
    title: str = field(metadata={"Description": "none"})
    description: str = field(metadata={"Description": "none"})
    thumbnailUrl: str = field(metadata={"Description": "none"})
    url: str = field(metadata={"Description": "none"})


@define(kw_only=True)
class Mod(BaseModel):
    id: int = field(metadata={"Description": "The mod id"})
    gameId: int = field(metadata={"Description": "The game id this mod is for"})
    name: str = field(metadata={"Description": "The name of the mod"})
    slug: str = field(metadata={"Description": "The mod slug that would appear in the URL"})
    links: ModLinks = field(converter=lambda x: ModLinks(**x),
                            metadata={"Description": "Relevant links for the mod such as Issue tracker and Wiki"})
    summary: str = field(metadata={"Description": "Mod summary"})
    status: ModStatus = field(converter=ModStatus, metadata={"Description": "Current mod status"})
    downloadCount: int = field(metadata={"Description": "Number of downloads for the mod"})
    isFeatured: bool = field(metadata={"Description": "Whether the mod is included in the featured mods list"})
    primaryCategoryId: int = field(
        metadata={"Description": "The main category of the mod as it was chosen by the mod author"})
    categories: List[Category] = field(converter=lambda v: [Category(**x) for x in v],
                                       metadata={"Description": "List of categories that this mod is related to"})
    classId: Optional[int] = field(default=None, metadata={"Description": "The class id this mod belongs to"})
    authors: List[ModAuthor] = field(converter=lambda v: [ModAuthor(**x) for x in v],
                                     metadata={"Description": "List of the mod's authors"})
    logo: ModAsset = field(converter=lambda x: ModAsset(**x), metadata={"Description": "The mod's logo asset"})
    screenshots: List[ModAsset] = field(converter=lambda v: [ModAsset(**x) for x in v],
                                        metadata={"Description": "List of screenshots assets"})
    mainFileId: int = field(metadata={"Description": "The id of the main file of the mod"})
    latestFiles: List[File] = field(converter=lambda v: [File(**x) for x in v],
                                    metadata={"Description": "List of latest files of the mod"})
    latestFilesIndexes: List[FileIndex] = field(converter=lambda v: [FileIndex(**x) for x in v], metadata={
        "Description": "List of file related details for the latest files of the mod"})
    latestEarlyAccessFilesIndexes: List[FileIndex] = field(converter=lambda v: [FileIndex(**x) for x in v], metadata={
        "Description": "List of file related details for the latest early access files of the mod"})
    dateCreated: str = field(metadata={"Description": "The creation date of the mod"})
    dateModified: str = field(metadata={"Description": "The last time the mod was modified"})
    dateReleased: str = field(metadata={"Description": "The release date of the mod"})
    allowModDistribution: Optional[bool] = field(default=None,
                                                 metadata={"Description": "Is mod allowed to be distributed"})
    gamePopularityRank: int = field(metadata={"Description": "The mod popularity rank for the game"})
    isAvailable: bool = field(metadata={
        "Description": "Is the mod available for search. This can be false when a mod is experimental, in a deleted state or has only alpha files"})
    thumbsUpCount: int = field(metadata={"Description": "The mod's thumbs up count"})
    rating: Optional[float] = field(default=None, metadata={"Description": "The mod's Rating"})

    hasCommentsEnabled: Optional[bool] = field(default=None, metadata={"Description": "none"})
    featuredProjectTag: Optional[Any] = field(default=None, metadata={"Description": "none"})
    serverAffiliation: Optional[Any] = field(default=None, metadata={"Description": "none"})
    socialLinks: Optional[Any] = field(default=None, metadata={"Description": "none"})


@define
class Pagination(BaseModel):
    index: int = field(
        metadata={"Description": "A zero based index of the first item that is included in the response"})
    pageSize: int = field(metadata={"Description": "The requested number of items to be included in the response"})
    resultCount: int = field(metadata={"Description": "The actual number of items that were included in the response"})
    totalCount: int = field(metadata={"Description": "The total number of items available by the request"})
