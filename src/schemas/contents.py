from enum import IntEnum, StrEnum


class CoreApiStatus(IntEnum):
    Private = 1
    Public = 2


class CoreStatus(IntEnum):
    Draft = 1
    Test = 2
    PendingReview = 3
    Rejected = 4
    Approved = 5
    Live = 6


class FileRelationType(IntEnum):
    EmbeddedLibrary = 1
    OptionalDependency = 2
    RequiredDependency = 3
    Tool = 4
    Incompatible = 5
    Include = 6


class FileReleaseType(IntEnum):
    Release = 1
    Beta = 2
    Alpha = 3


class FileStatus(IntEnum):
    Processing = 1
    ChangesRequired = 2
    UnderReview = 3
    Approved = 4
    Rejected = 5
    MalwareDetected = 6
    Deleted = 7
    Archived = 8
    Testing = 9
    Released = 10
    ReadyForReview = 11
    Deprecated = 12
    Baking = 13
    AwaitingPublishing = 14
    FailedPublishing = 15
    Cooking = 16
    Cooked = 17
    UnderManualReview = 18
    ScanningForMalware = 19
    ProcessingFile = 20
    PendingRelease = 21
    ReadyForCooking = 22
    PostProcessing = 23


class GameVersionStatus(IntEnum):
    Approved = 1
    Deleted = 2
    New = 3


class GameVersionTypeStatus(IntEnum):
    Normal = 1
    Deleted = 2


class HashAlgo(IntEnum):
    Sha1 = 1
    Md5 = 2


class ModLoaderInstallMethod(IntEnum):
    ForgeInstaller = 1
    ForgeJarInstall = 2
    ForgeInstaller_v2 = 3
    FabricInstaller = 4
    QuiltInstaller = 5
    NeoForgeInstaller = 6


class ModLoaderType(IntEnum):
    Any = 0
    Forge = 1
    Cauldron = 2
    LiteLoader = 3
    Fabric = 4
    Quilt = 5
    NeoForge = 6


class ModsSearchSortField(IntEnum):
    Featured = 1
    Popularity = 2
    LastUpdated = 3
    Name = 4
    Author = 5
    TotalDownloads = 6
    Category = 7
    GameVersion = 8
    EarlyAccess = 9
    FeaturedReleased = 10
    ReleasedDate = 11
    Rating = 12


class ModStatus(IntEnum):
    New = 1
    ChangesRequired = 2
    UnderSoftReview = 3
    Approved = 4
    Rejected = 5
    ChangesMade = 6
    Inactive = 7
    Abandoned = 8
    Deleted = 9
    UnderReview = 10


class SortOrder(StrEnum):
    Asc = "asc"
    Desc = "desc"
