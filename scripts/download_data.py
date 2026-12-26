from pathlib import Path
import tempfile
import requests
import zipfile
import logging

logger = logging.getLogger(__name__)
FORMAT = '%(asctime)s %(levelname)s %(message)s'
logging.basicConfig(level=logging.INFO, format=FORMAT)


urls = {
    "images.zip": "https://data.broadinstitute.org/bbbc/BBBC039/images.zip",
    "masks.zip": "https://data.broadinstitute.org/bbbc/BBBC039/masks.zip",
    "metadata.zip": "https://data.broadinstitute.org/bbbc/BBBC039/metadata.zip"
    }


def download_and_extract(name, url, data_dir):

    response = requests.get(url, stream=True, timeout=60)
    response.raise_for_status()  # Raise an error for bad HTTP status codes 

    with tempfile.TemporaryDirectory() as tmpdirname:
        zip_path = Path(tmpdirname) / name
        logger.info("Created temporary directory")
        with open(zip_path, mode="wb") as file:
            for chunk in response.iter_content(chunk_size=1024 * 1024):
                file.write(chunk)

        logger.info(f"Unzipping of {name} initiated")
        with zipfile.ZipFile(zip_path) as archive:
            archive.extractall(data_dir)


def main():
    data_dir = "data"
    try:
        for name, url in urls.items():
            logger.info(f"Started downloading {name}")
            download_and_extract(name, url, data_dir)
            logger.info(f"Done with the {name}")

    except requests.RequestException as error:
        logger.error(f"Download of file {name} failed : {error}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()