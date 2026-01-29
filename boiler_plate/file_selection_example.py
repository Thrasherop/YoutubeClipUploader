"""
Example usage of FileSelectionService

Demonstrates how to use the FileSelectionService to select files and directories
"""

from services.FileSelectionService import FileSelectionService
from models.FileSelection import FileSelection, DirectorySelection, FileListSelection


def example_select_files():
    """Example: Select multiple files"""
    print("\n=== Example: Select Multiple Files ===")
    
    service = FileSelectionService()
    
    # Select video files
    selection = service.select_files(
        title="Select video files",
        file_types=[
            ("Video files", "*.mp4 *.avi *.mkv *.mov"),
            ("All files", "*.*")
        ]
    )
    
    print(f"Selection type: {selection.get_selection_type()}")
    print(f"Number of files: {len(selection.get_paths())}")
    
    for file_path in selection.get_paths():
        print(f"  - {file_path.name} ({file_path.stat().st_size / (1024*1024):.2f} MB)")


def example_select_directory():
    """Example: Select a directory and filter by extension"""
    print("\n=== Example: Select Directory ===")
    
    service = FileSelectionService()
    
    # Select directory with video files only
    selection = service.select_directory(
        title="Select directory containing videos",
        file_extensions=['.mp4', '.avi', '.mkv', '.mov'],
        recursive=False  # Only files in the selected directory, not subdirectories
    )
    
    print(f"Selection type: {selection.get_selection_type()}")
    print(f"Directory: {selection.get_directory()}")
    print(f"Number of files: {len(selection.get_paths())}")
    
    for file_path in selection.get_paths():
        print(f"  - {file_path.name}")


def example_select_directory_recursive():
    """Example: Select a directory recursively"""
    print("\n=== Example: Select Directory (Recursive) ===")
    
    service = FileSelectionService()
    
    # Select directory and include all subdirectories
    selection = service.select_directory(
        title="Select directory (will search subdirectories)",
        file_extensions=['.mp4', '.avi'],
        recursive=True  # Include subdirectories
    )
    
    print(f"Directory: {selection.get_directory()}")
    print(f"Number of files found (including subdirectories): {len(selection.get_paths())}")
    
    for file_path in selection.get_paths():
        # Show relative path from selected directory
        try:
            relative = file_path.relative_to(selection.get_directory())
            print(f"  - {relative}")
        except ValueError:
            print(f"  - {file_path}")


def example_single_file():
    """Example: Select a single file"""
    print("\n=== Example: Select Single File ===")
    
    service = FileSelectionService()
    
    file_path = service.select_single_file(
        title="Select a video file",
        file_types=[
            ("Video files", "*.mp4 *.avi *.mkv"),
            ("All files", "*.*")
        ]
    )
    
    if file_path:
        print(f"Selected file: {file_path}")
        print(f"File size: {file_path.stat().st_size / (1024*1024):.2f} MB")
    else:
        print("No file selected (cancelled)")


def example_process_selection(selection: FileSelection):
    """Example: Process a FileSelection object (works with any subclass)"""
    print("\n=== Processing Selection ===")
    print(f"Selection type: {selection.get_selection_type()}")
    print(f"String representation: {selection}")
    
    # Get all files regardless of selection type
    files = selection.get_paths()
    
    print(f"\nProcessing {len(files)} file(s):")
    for i, file_path in enumerate(files, 1):
        print(f"{i}. {file_path.name}")
        # Here you could upload to YouTube, process the file, etc.
    
    # Type-specific handling
    if isinstance(selection, DirectorySelection):
        print(f"\nNote: This was a directory selection from: {selection.get_directory()}")
    elif isinstance(selection, FileListSelection):
        print(f"\nNote: This was a file list selection")


if __name__ == "__main__":
    print("FileSelectionService Examples")
    print("=" * 50)
    
    # Uncomment the example you want to run:
    
    example_select_files()
    # example_select_directory()
    # example_select_directory_recursive()
    # example_single_file()
    
    # Example of processing the selection polymorphically
    # service = FileSelectionService()
    # selection = service.select_files()  # or service.select_directory()
    # example_process_selection(selection)
