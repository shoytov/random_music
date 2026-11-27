from dotenv import load_dotenv
from envparse import env

from enums import ReleaseTypeParams

load_dotenv()

APP_NAME = "Random Music"
DISCOGS_TOKEN = env("DISCOGS_TOKEN", cast=str)
DISCOGS_DEFAULT_FOLDER = env("DISCOGS_DEFAULT_FOLDER", cast=int)
RELEASE_TYPE_PARAM = env(
    "RELEASE_TYPE_PARAM",
    cast=str,
    default=ReleaseTypeParams.VINYL,  # type: ignore
)

USER_AGENT = env("USER_AGENT", cast=str)
ACCEPT_HEADER = env("ACCEPT_HEADER", cast=str)
ACCEPT_LANGUAGE_HEADER = env("ACCEPT_LANGUAGE_HEADER", cast=str)
ACCEPT_ENCODING_HEADER = env("ACCEPT_ENCODING_HEADER", cast=str)
