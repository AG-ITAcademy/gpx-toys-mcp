"""Save one GPX Toys file from a downloaded Postman response. Requires Python 3."""
import argparse
import base64
import json
from pathlib import Path


def unpack(source, destination, step=None):
    response = json.loads(source.read_text(encoding="utf-8-sig"))
    if step:
        run = response["run"]
        if run["failures"]:
            raise ValueError("Check every result before exporting.")
        [item] = [row for row in run["executions"] if row["item"]["name"].startswith(step+" ")]
        response = json.loads(bytes(item["response"]["stream"]["data"]))
    if response.get("jsonrpc") == "2.0":
        response = response["result"]["structuredContent"]
    file = response["file"]
    raw = base64.b64decode(file["base64"], validate=True)
    formats = {
        ".fit": ("application/octet-stream", raw[8:12] == b".FIT"),
        ".pdf": ("application/pdf", raw.startswith(b"%PDF-")),
        ".png": ("image/png", raw.startswith(b"\x89PNG\r\n\x1a\n")),
        ".mp4": ("video/mp4", raw[4:8] == b"ftyp"),
    }
    extension = destination.suffix.lower()
    if extension not in formats or formats[extension] != (file["media_type"], True):
        raise ValueError("File type or signature mismatch. Check the step and output extension.")
    with destination.open("xb") as stream:
        stream.write(raw)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("response", type=Path, help="Local response JSON from the runner")
    parser.add_argument("output", type=Path, help="New .fit, .pdf, .png or .mp4 file")
    parser.add_argument("--step", choices=("1.4", "1.7", "3.1", "3.2", "3.3"), help="Read this step from a passing Newman JSON report instead")
    args = parser.parse_args()
    try:
        unpack(args.response, args.output, args.step)
    except FileExistsError:
        parser.error("Choose a new file name. The destination already exists.")
    except (OSError, KeyError, TypeError, AttributeError, ValueError, OverflowError):
        parser.error("Check the response JSON, output extension and folder permissions.")
    print("Saved", args.output)


if __name__ == "__main__":
    main()
