from random import choice

import orjson
from discogs_client import Client
from tqdm import tqdm

from enums import ReleaseTypeDiscogs, ReleaseTypeParams


class ChoiceService:
    def __init__(
        self,
        discogs_client: Client,
        folder_id: int,
        use_cache: bool,
        release_type: ReleaseTypeParams,
    ):
        self.discogs_client = discogs_client
        self.owner = discogs_client.identity()
        self.folder_id = folder_id
        self.use_cache = use_cache
        self.release_type = release_type

    def _from_discogs(self) -> dict:
        data = {}
        releases = self.owner.collection_folders[self.folder_id].releases

        with tqdm(
            total=len(releases),  # type: ignore
            ascii=True,
            desc="Fetching releases",
        ) as pbar:
            for index, item in enumerate(releases):
                artists = (
                    item.release.artists_sort if item.release.artists_sort else item.release.artists
                )

                try:
                    image = item.release.images[0]["uri"]
                except (IndexError, AttributeError):
                    image = ""

                try:
                    format = item.release.formats[0]["name"]
                except (IndexError, AttributeError):
                    format = ""

                data[str(index)] = {
                    "title": item.release.title,
                    "image": image,
                    "artists": artists,
                    "format": format,
                    "year": item.release.year,
                }
                pbar.update(1)

        with open(f"data_{self.folder_id}.json", "w") as f:
            f.write(orjson.dumps(data).decode("utf-8"))

        return data

    def _from_cache(self) -> dict:
        try:
            with open(f"data_{self.folder_id}.json", "r") as f:
                return orjson.loads(f.read())
        except (FileNotFoundError, orjson.JSONDecodeError):
            return self._from_discogs()

    def make_choice(self) -> dict:
        if self.use_cache:
            data = self._from_cache()
        else:
            data = self._from_discogs()

        match self.release_type:
            case ReleaseTypeParams.ALL:
                pass
            case ReleaseTypeParams.CD:
                data = {k: v for k, v in data.items() if v["format"] == ReleaseTypeDiscogs.CD}
            case ReleaseTypeParams.VINYL:
                data = {k: v for k, v in data.items() if v["format"] == ReleaseTypeDiscogs.VINYL}

        random_item = choice(list(data.items()))
        return random_item[1]
