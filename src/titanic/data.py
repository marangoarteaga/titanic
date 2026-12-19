import logging
import shutil
import subprocess
import zipfile

from titanic import config
from titanic.logging_utils import setup_logging

log = logging.getLogger(__name__)

COMPETITION = "titanic"

def download_data()->None:
    if config.RAW_DATA.exists():
        log.info("Data already downloaded to %s", config.RAW_DATA.parent)
        return
    if shutil.which("Kaggle") is None:
        raise RuntimeError("The Kaggle client is missing: python -m pip install -e '.[data]'")

    raw_dir = config.RAW_DATA.parent
    raw_dir.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["kaggle", "competitions", "download", "-c", COMPETITION, "-p", str(raw_dir)],
        check=True,
    )
    zip_path = raw_dir / f"{COMPETITION}.zip"
    with zipfile.ZipFile(zip_path) as zf:
        zf.extractall(raw_dir)
        zip_path.unlink()
        log.info("Data extracted on %s", raw_dir)

def main() -> None:
    setup_logging()
    download_data()

if __name__ == "__main__":
    main()
