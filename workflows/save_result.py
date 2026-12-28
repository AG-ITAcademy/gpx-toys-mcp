"""Save a GPX Toys FIT or PNG response from Postman or Make, entirely offline."""
import base64
import json
import sys
from pathlib import Path


def decode(response):
    # Make can wrap a single HTTP result in an output bundle.
    if isinstance(response, list) and len(response) == 1:
        response = response[0]
    if isinstance(response, dict) and "data" in response:
        response = response["data"]
    if not isinstance(response, dict) or not isinstance(response.get("file"), dict):
        raise ValueError("Save the complete JSON response from to_fit or poster.")

    file = response["file"]
    data = base64.b64decode(file["base64"], validate=True)
    if file["media_type"] == "image/png" and data.startswith(b"\x89PNG\r\n\x1a\n"):
        return "poster.png", data
    if file["media_type"] == "application/octet-stream" and data[8:12] == b".FIT":
        if data[0] + int.from_bytes(data[4:8], "little") + 2 == len(data):
            return "course.fit", data
    raise ValueError("Expected a complete FIT course or PNG poster.")


def main(path):
    # Ignore names in the response and never overwrite a local file.
    with path.open("rb") as source:
        raw = source.read(8 * 1024 * 1024 + 1)
    if len(raw) > 8 * 1024 * 1024:
        raise ValueError("JSON file exceeds 8 MiB.")
    name, data = decode(json.loads(raw))
    with path.with_name(name).open("xb") as output:
        output.write(data)
    print(f"Saved {name} beside the JSON file ({len(data):,} bytes).")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python save_result.py response.json")
    try:
        main(Path(sys.argv[1]))
    except FileExistsError:
        sys.exit("Keeping the existing output. Move the JSON into an empty folder and try again.")
    except (OSError, KeyError, TypeError, ValueError, RecursionError) as error:
        sys.exit(f"Could not save this response. {error}")
