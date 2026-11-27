from enum import StrEnum


class ReleaseTypeParams(StrEnum):
    ALL = "all"
    CD = "cd"
    VINYL = "vinyl"

    @classmethod
    def choice(cls) -> list[str]:
        return [param.value for param in cls]


class ReleaseTypeDiscogs(StrEnum):
    CD = "CD"
    VINYL = "Vinyl"
