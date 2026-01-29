# FileSelectionService

A Python service for selecting files and directories using GUI dialogs, with object-oriented results.

## Overview

The `FileSelectionService` provides an easy-to-use interface for file and directory selection, returning structured data objects that make it simple to work with the selected files.

## Components

### Service Class

- **`FileSelectionService`**: Main service for file/directory selection operations

### Data Models

- **`FileSelection`**: Abstract base class for all selection types
- **`DirectorySelection`**: Represents a directory selection with optional filtering
- **`FileListSelection`**: Represents multiple explicitly selected files

## Installation

No additional dependencies required beyond the project's base requirements. Uses Python's built-in `tkinter` for GUI dialogs.

## Usage

### Basic File Selection

```python
from services.FileSelectionService import FileSelectionService

# Create service instance
service = FileSelectionService()

# Select multiple files
selection = service.select_files(
    title="Select video files",
    file_types=[
        ("Video files", "*.mp4 *.avi *.mkv"),
        ("All files", "*.*")
    ]
)

# Get selected file paths
for file_path in selection.get_paths():
    print(f"Selected: {file_path}")
```

### Directory Selection

```python
from services.FileSelectionService import FileSelectionService

# Create service instance
service = FileSelectionService()

# Select directory (non-recursive, filter by extension)
selection = service.select_directory(
    title="Select video directory",
    file_extensions=['.mp4', '.avi'],
    recursive=False
)

print(f"Directory: {selection.get_directory()}")
print(f"Files found: {len(selection.get_paths())}")
```

### Recursive Directory Selection

```python
# Select directory and search subdirectories
selection = service.select_directory(
    title="Select root directory",
    file_extensions=['.mp4', '.mkv'],
    recursive=True  # Include all subdirectories
)

for file_path in selection.get_paths():
    print(f"Found: {file_path}")
```

### Single File Selection

```python
# Select just one file
file_path = service.select_single_file(
    title="Select a video",
    file_types=[("Videos", "*.mp4 *.avi")]
)

if file_path:
    print(f"Selected: {file_path}")
```

### Polymorphic Processing

The power of the object hierarchy allows you to write code that works with any selection type:

```python
def process_selection(selection: FileSelection):
    """Process any type of file selection"""
    print(f"Selection type: {selection.get_selection_type()}")
    print(f"Total files: {len(selection.get_paths())}")
    
    # Process all files regardless of how they were selected
    for file_path in selection.get_paths():
        print(f"Processing: {file_path}")
        # Upload, convert, analyze, etc.

# Works with both file list and directory selections
file_selection = service.select_files()
process_selection(file_selection)

directory_selection = service.select_directory()
process_selection(directory_selection)
```

## FileSelectionService Methods

### `select_files()`

Open a file dialog to select multiple files.

**Parameters:**
- `title` (str): Dialog window title
- `file_types` (List[tuple]): File type filters, e.g., `[("Videos", "*.mp4"), ("All", "*.*")]`
- `initial_dir` (str, optional): Initial directory to open

**Returns:** `FileListSelection`

### `select_directory()`

Open a dialog to select a directory.

**Parameters:**
- `title` (str): Dialog window title
- `initial_dir` (str, optional): Initial directory to open
- `file_extensions` (List[str], optional): File extensions to filter (e.g., `['.mp4', '.avi']`)
- `recursive` (bool): Whether to include subdirectories (default: False)

**Returns:** `DirectorySelection`

### `select_single_file()`

Open a file dialog to select a single file.

**Parameters:**
- `title` (str): Dialog window title
- `file_types` (List[tuple]): File type filters
- `initial_dir` (str, optional): Initial directory to open

**Returns:** `Path` or `None`

## Data Models

### FileSelection (Abstract Base Class)

**Methods:**
- `get_paths() -> List[Path]`: Get all file paths from the selection
- `get_selection_type() -> str`: Get the type of selection ('directory' or 'file_list')

### DirectorySelection

Represents a directory selection with optional filtering.

**Constructor:**
- `directory_path` (str): Path to the selected directory
- `file_extensions` (List[str], optional): Extensions to filter (e.g., `['.mp4']`)
- `recursive` (bool): Include subdirectories (default: False)

**Additional Methods:**
- `get_directory() -> Path`: Get the directory path

### FileListSelection

Represents multiple explicitly selected files.

**Constructor:**
- `file_paths` (List[str]): List of selected file paths

## Examples

See `boiler_plate/file_selection_example.py` for comprehensive examples including:
- Selecting multiple files
- Selecting directories with filters
- Recursive directory scanning
- Single file selection
- Polymorphic processing

## Integration Example

Here's how you might integrate this with the YouTubeService:

```python
from services.FileSelectionService import FileSelectionService
from services.YouTubeService import YouTubeService
from enums.YoutubePrivacySetting import YoutubePrivacySetting

# Initialize services
file_service = FileSelectionService()
youtube_service = YouTubeService()

# Select videos to upload
selection = file_service.select_directory(
    title="Select video directory",
    file_extensions=['.mp4', '.avi', '.mkv'],
    recursive=False
)

print(f"Found {len(selection.get_paths())} videos to upload")

# Upload each video
for video_path in selection.get_paths():
    print(f"Uploading: {video_path.name}")
    
    result = youtube_service.upload_video(
        video_file=str(video_path),
        title=video_path.stem,  # Use filename without extension
        description=f"Uploaded from {selection.get_directory()}",
        privacy_status=YoutubePrivacySetting.UNLISTED
    )
    
    print(f"  ✓ Uploaded: {result['url']}")
```

## Notes

- All file paths are returned as `pathlib.Path` objects for easy manipulation
- Directory selections automatically filter and sort files
- File selections automatically validate that files exist
- The service automatically manages the tkinter GUI lifecycle
- Dialog windows are hidden after selection (no visible main window)
