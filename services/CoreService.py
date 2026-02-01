from enums.VideoStatus import VideoStatus
from objects.Video import Video
from services.DirectoryRecordService import DirectoryRecordService
from services.FileSelectionService import FileSelectionService
from services.YouTubeService import YouTubeService

from objects.FileSelection import FileSelection
from objects.Context import Context

class CoreService:

    def __init__(self):
        
        # Initialize Services
        self.file_service = FileSelectionService()
        self.directory_record_service = DirectoryRecordService()
        self.youtube_service = YouTubeService()

        # Initialize context
        self.context = Context(self.directory_record_service, self.file_service, self.youtube_service)

        pass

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
        status = self._upload_file_selection(selection)

        return status


    def _upload_file_selection(self, selection : FileSelection, log : bool = False) -> bool:

        # Loop through videos, uploading and updating the record as we go
        statuses : dict[str, VideoStatus] = {} # maps path to status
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
            print(f"Added {this_video.filename} to {len(statuses)} playlists.")

            # Record status
            statuses[file_path] = this_video.status


        return statuses  
