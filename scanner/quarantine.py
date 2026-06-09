import os
import shutil

QUARANTINE_FOLDER = r"C:\Quarantine"

def quarantine_file(filepath):

    try:
        os.makedirs(
            QUARANTINE_FOLDER,
            exist_ok=True
        )

        filename = os.path.basename(
            filepath
        )

        destination = os.path.join(
            QUARANTINE_FOLDER,
            filename
        )

        shutil.move(
            filepath,
            destination
        )

        return destination

    except Exception as e:
        print(
            f"Quarantine Error: {e}"
        )
        return None