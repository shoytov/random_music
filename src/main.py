import argparse
from io import BytesIO

import discogs_client
import requests
from PIL import Image
from term_image.image import AutoImage

import settings
from enums import ReleaseTypeParams
from services.choice_service import ChoiceService

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Random Music parameters")
    parser.add_argument("-n", type=int, help="The folder number on Discogs")
    parser.add_argument("-t", type=str, help=f"The type of release. {ReleaseTypeParams.choice()}")
    parser.add_argument("--no-cache", action="store_true", help="Disable cache")
    args = parser.parse_args()

    folder = args.n if args.n is not None else settings.DISCOGS_DEFAULT_FOLDER
    release_type = args.t if args.t is not None else settings.RELEASE_TYPE_PARAM
    use_cache = not args.no_cache

    discogs = discogs_client.Client(settings.APP_NAME, user_token=settings.DISCOGS_TOKEN)

    service = ChoiceService(discogs, folder, use_cache, release_type)  # type: ignore
    result: dict = service.make_choice()

    try:
        headers = {
            "User-Agent": settings.USER_AGENT,
            "Accept": settings.ACCEPT_HEADER,
            "Accept-Language": settings.ACCEPT_LANGUAGE_HEADER,
            "Accept-Encoding": settings.ACCEPT_ENCODING_HEADER,
        }
        response = requests.get(result["image"], headers=headers)  # type: ignore
        response.raise_for_status()

        img = Image.open(BytesIO(response.content))
        image = AutoImage(img)
        image.draw()
        print("Исполнитель:", result["artists"])
        print("Название:", result["title"])
        print("Тип:", result["format"])
    except (requests.exceptions.RequestException, IOError) as e:
        print(e)
