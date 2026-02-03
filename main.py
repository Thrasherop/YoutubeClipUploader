from pathlib import Path
from enums import YoutubeCategory
from enums.YoutubeCategory import YouTubeCategory
from services.CoreService import CoreService
from services.YouTubeService import YouTubeService
from services.FileSelectionService import FileSelectionService
from pprint import pprint


# Grab file(s)/directories
# print("grabbing file selection...")
# fileService = FileSelectionService()
# selection = fileService.select_files(
#     title="Select video files",
#     file_types=[
#         ("Video files", "*.mp4 *.avi *.mkv *.mov"),
#         ("All files", "*.*")
#     ]
# )
# print("Selected files:")
# pprint(selection)

# # upload selection
# yt = YouTubeService("secrets/client_secrets.json", "secrets/token.pickle")

# statuses : dict = {}
# file : Path
# for file in selection.get_paths():
#     print(f"Uploading {file.name}...", end="")
#     path = file
#     result = yt.upload_video(file, title=file.name, description="Testing upload", category_id=YouTubeCategory.GAMING)
#     print("Complete.")

def main():

    core = CoreService()
    status = core.upload_selection()
    # status = core.sort_playlist_via_description("Overwatch 2")

    pprint(status)


if __name__ == "__main__":
    main()