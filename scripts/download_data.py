import zipfile
import requests
import logging

logger = logging.getLogger(__name__)
FORMAT = '%(asctime)s %(clientip)-15s %(user)-8s %(message)s'
logging.basicConfig(level=logging.INFO, format=FORMAT)


urls = {
    "images.zip": "https://data.broadinstitute.org/bbbc/BBBC039/images.zip",
    "masks.zip": "https://data.broadinstitute.org/bbbc/BBBC039/masks.zip",
    "metadata.zip": "https://data.broadinstitute.org/bbbc/BBBC039/metadata.zip"
    }

try:

    for name, url in urls.items():
        logger.info(f"Started downloading {name} #")
        response = requests.get(url, stream=True, timeout=60)
        response.raise_for_status()  # Raise an error for bad HTTP status codes 

        with open(name, mode="wb") as file:
            for chunk in response.iter_content(chunk_size=10 * 1024):
                file.write(chunk)
        logger.info(f"Finished extracting {name}")

        logger.info(f"Unzipping of {name} initiated #")
        with zipfile.ZipFile(name) as archive:
            archive.extractall("data")

        logger.info(f"Done with the {name}")

except requests.RequestException as error:
    logger.error(f"Download of file {name} failed : {error}")
    raise SystemExit(1)
