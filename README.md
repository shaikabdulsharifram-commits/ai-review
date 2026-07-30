import os
import json
import csv
import datetime

def collect_repo_metadata(repo_path="."):
    """Collect basic metadata about the repository."""
    metadata = {
        "repository_name": os.path.basename(os.path.abspath(repo_path)),
        "primary_language": "Python",
        "total_files": 0,
        "total_size_bytes": 0,
        "file_details": [],
        "generated_at": datetime.datetime.now().isoformat()
    }

    for root, _, files in os.walk(repo_path):
        for file in files:
            if file.endswith(".py"):
                file_path = os.path.join(root, file)
                size = os.path.getsize(file_path)
                metadata["total_files"] += 1
                metadata["total_size_bytes"] += size
                metadata["file_details"].append({
                    "file_name": file,
                    "path": file_path,
                    "size_bytes": size
                })
    return metadata


def export_metadata(metadata):
    """Export metadata to CSV and JSON files."""
    # JSON output
    with open("metadata.json", "w", encoding="utf-8") as json_file:
        json.dump(metadata, json_file, indent=4)

    # CSV output
    with open("report.csv", "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["File Name", "Path", "Size (bytes)"])
        for item in metadata["file_details"]:
            writer.writerow([item["file_name"], item["path"], item["size_bytes"]])


if __name__ == "__main__":
    repo_metadata = collect_repo_metadata(".")
    export_metadata(repo_metadata)
    print("✅ Metadata analysis complete — 'report.csv' and 'metadata.json' generated.")
