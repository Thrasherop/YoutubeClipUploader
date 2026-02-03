from typing import Union, Dict, Any, List
from pprint import pprint

from enums.VideoStatus import VideoStatus
from services.DirectoryRecordService import DirectoryRecordService
from services.FileSelectionService import FileSelectionService
from services.YouTubeService import YouTubeService

from objects.FileSelection import FileSelection
from objects.Context import Context
from objects.Video import Video

class CoreService:

    def __init__(self):
        
        # Initialize Services
        self.file_service = FileSelectionService()
        self.directory_record_service = DirectoryRecordService()
        self.youtube_service = YouTubeService()

        # Initialize context
        self.context = Context(self.directory_record_service, self.file_service, self.youtube_service)


    def upload_selection(self, log : bool = False) -> bool:

        # Fetch selection from user
        selection : FileSelection = self.file_service.select_files(
            title="Select video files",
            file_types=[
                ("Video files", "*.mp4 *.avi *.mkv *.mov"),
                ("All files", "*.*")
            ]
        )

        # Upload videos
        data = self._upload_file_selection(selection)

        # Sort
        self._sort_playlists_by_description(data['touched_playlists'])

        return data["statuses"]


    def sort_playlist_via_description(self, playlist_name : str) -> Dict[str, dict]:

        return self._sort_playlists_by_description([playlist_name])


    def _upload_file_selection(self, selection : FileSelection, log : bool = False) -> dict[str, Any]:

        # Loop through videos, uploading and updating the record as we go
        statuses : dict[str, VideoStatus] = {} # maps path to status
        touched_playlists = set[str]()
        for file_path in selection.get_paths():

            # Get video object
            this_video : Video = Video(file_path, self.context)
            
            # Check if it is already uploaded
            if this_video.is_uploaded():
                print(f"Skipping {this_video.filename}: already uploaded.", end="")
                statuses[file_path] = this_video.status
            else:
                # Upload
                print(f"Uploading {this_video.filename}...", end="")
                result = this_video.upload_to_youtube()
                print(f"{"Success." if result else "Failed."}")

            # Organize to playlists based on game AND date
            print(f"Adding {this_video.filename} to playlists...", end="")
            this_video.update_playlists()
            print(f"Added {this_video.filename} to {len(result)} playlists.")

            # Record status
            statuses[file_path] = this_video.status

        final_return = {
            "statuses" : statuses,
            "touched_playlists" : touched_playlists
        }

        return final_return  


    def _sort_playlists_by_description(self, playlists_to_sort : Union[List[str], set[str]]) -> Dict[str, dict]:

        statuses = {}
        for playlist in playlists_to_sort:

            print(f"Sorting {playlist} (Playlist)...", end="")

            # get playlist id
            playlist_id = self.youtube_service.get_playlist_id_by_name(playlist)

            # make it sort
            status = self.youtube_service.sort_playlist_by_description_date(playlist_id)

            if len(status['errors']) > 0:
                print("Had an error sorting a playlist!")
                pprint(status)
            else:
                print("Success.")

            # Add this to statuses for this playlist
            statuses[playlist] = status

        
        return statuses

