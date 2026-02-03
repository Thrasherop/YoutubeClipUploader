# YouTube Clip Uploader

A Python service for managing YouTube videos and playlists using the YouTube Data API v3.

Instructions from AI for me to set up:

## Features

- ✅ Upload videos to YouTube
- ✅ Modify video descriptions, titles, and tags
- ✅ Create playlists
- ✅ Add/remove videos from playlists
- ✅ Get video and playlist information
- ✅ OAuth2 authentication with token persistence

## Setup

### 1. Install Dependencies

First, activate your virtual environment and install the required packages:

```powershell
.\venv\Scripts\Activate.ps1 
pip install -r requirements.txt
```

### 2. Set Up Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable the **YouTube Data API v3**:
   - Navigate to "APIs & Services" > "Library"
   - Search for "YouTube Data API v3"
   - Click "Enable"

### 3. Configure OAuth Consent Screen

1. Go to "APIs & Services" > "OAuth consent screen" (at the bottom of the page)
2. Choose "External" user type and click "Create"
3. Fill in the required fields:
   - App name (e.g., "YouTube Clip Manager")
   - User support email (your email)
   - Developer contact information (your email)
4. Click "Save and Continue" through the scopes section (no changes needed)
5. **Add Yourself as a Test User** (IMPORTANT TO ADD YOURSELF):
   - In the sidebar, click on **"Audience"**
   - Under "Test users" section, click **"+ ADD USERS"**
   - Add your email address(es):
     - Your main Google account email
     - Any email associated with your YouTube clips channel
   - Click "Save"
6. Click "Save and Continue" and then "Back to Dashboard"

### 4. Create OAuth2 Credentials

1. Go to "APIs & Services" > "Credentials"
2. Click "Create Credentials" > "OAuth client ID"
3. For application type, select "Desktop app"
4. Give it a name (e.g., "YouTube Uploader Client")
5. Click "Create"
6. Download the credentials JSON file
7. Rename it to `client_secrets.json` and place it in this directory

## Choosing Your Upload Channel

### For Dedicated Clips Channel (Recommended)

1. **Create your dedicated channel first** on YouTube.com
2. **Run the verification script** to authenticate:
   ```powershell
   python check_channel.py
   ```
3. When the browser opens, **select your new clips channel**
4. Verify the output shows the correct channel name

### Switching Channels

To switch to a different channel:
```powershell
Remove-Item token.pickle
python check_channel.py  # Re-authenticate with different channel
```

### Multiple Channels

To manage multiple channels simultaneously:
```python
# Gaming clips channel
gaming_yt = YouTubeService(token_file='token_gaming.pickle')

# Personal channel
personal_yt = YouTubeService(token_file='token_personal.pickle')
```

## Usage

### Quick Start

```python
from YouTubeService import YouTubeService
from youtube_categories import YouTubeCategory

# Initialize the service (will open browser for OAuth on first run)
yt = YouTubeService()

# Verify which channel you're uploading to
channel = yt.get_my_channel_info()
print(f"Uploading to: {channel['title']}")

# Upload a video with readable category enum
video = yt.upload_video(
    video_file='path/to/video.mp4',
    title='My Video Title',
    description='Video description',
    category_id=YouTubeCategory.GAMING,  # Use enum for readability!
    tags=['tag1', 'tag2'],
    privacy_status='private'  # 'public', 'private', or 'unlisted'
)
print(f"Uploaded: {video['url']}")

# Update video description
yt.update_video_description(
    video_id=video['video_id'],
    new_description='Updated description',
    update_title='New Title'  # Optional
)

# Create a playlist
playlist = yt.create_playlist(
    title='My Playlist',
    description='Playlist description',
    privacy_status='private'
)

# Add video to playlist
yt.add_video_to_playlist(
    playlist_id=playlist['playlist_id'],
    video_id=video['video_id']
)

# Get playlist items
items = yt.get_playlist_items(playlist['playlist_id'])
for item in items:
    print(f"{item['title']} - {item['video_id']}")

# Remove video from playlist
yt.remove_video_from_playlist(
    playlist_item_id=items[0]['playlist_item_id']
)
```

### Run the Example

```powershell
python main.py
```

On first run, a browser window will open asking you to authorize the application. After authorization, credentials will be saved to `token.pickle` for future use.

## API Reference

### YouTubeService Class

#### `__init__(client_secrets_file='client_secrets.json', token_file='token.pickle')`
Initialize the YouTube service with OAuth2 credentials.

#### `upload_video(video_file, title, description='', category_id='22', tags=None, privacy_status='private')`
Upload a video to YouTube.

**Parameters:**
- `video_file` (str): Path to video file
- `title` (str): Video title
- `description` (str): Video description
- `category_id` (str): YouTube category ID (default: 22 - People & Blogs)
- `tags` (list): List of tags
- `privacy_status` (str): 'public', 'private', or 'unlisted'

**Returns:** Dict with video_id, title, description, url

#### `update_video_description(video_id, new_description, update_title=None, update_tags=None)`
Update a video's description and optionally its title and tags.

**Parameters:**
- `video_id` (str): YouTube video ID
- `new_description` (str): New description
- `update_title` (str, optional): New title
- `update_tags` (list, optional): New tags

**Returns:** Dict with updated video information

#### `create_playlist(title, description='', privacy_status='private')`
Create a new playlist.

**Parameters:**
- `title` (str): Playlist title
- `description` (str): Playlist description
- `privacy_status` (str): 'public', 'private', or 'unlisted'

**Returns:** Dict with playlist_id, title, description, url

#### `add_video_to_playlist(playlist_id, video_id, position=None)`
Add a video to a playlist.

**Parameters:**
- `playlist_id` (str): Playlist ID
- `video_id` (str): Video ID
- `position` (int, optional): Position in playlist (0-indexed)

**Returns:** Dict with playlist_item_id, playlist_id, video_id, position

#### `remove_video_from_playlist(playlist_item_id)`
Remove a video from a playlist.

**Parameters:**
- `playlist_item_id` (str): Playlist item ID (not video ID!)

**Returns:** bool (True if successful)

#### `get_playlist_items(playlist_id, max_results=50)`
Get all videos in a playlist.

**Parameters:**
- `playlist_id` (str): Playlist ID
- `max_results` (int): Maximum number of results

**Returns:** List of dicts with playlist item information

#### `get_my_playlists(max_results=25)`
Get user's playlists.

**Parameters:**
- `max_results` (int): Maximum number of results

**Returns:** List of dicts with playlist information

#### `get_video_info(video_id)`
Get detailed information about a video.

**Parameters:**
- `video_id` (str): YouTube video ID

**Returns:** Dict with video information including title, description, tags, views, likes, etc.

#### `get_my_channel_info()`
Get information about the authenticated channel.

**Returns:** Dict with channel_id, title, description, custom_url, subscriber_count, video_count, view_count, thumbnail_url, url

## API Quota Limits & Increases

### Default Quota
- **Daily Limit:** 10,000 units
- **Video Upload:** ~1,600 units each
- **Default capacity:** ~6 uploads per day

### Request a Quota Increase (Free!)

For batch uploads of several dozen videos, you'll need to request a quota increase:

1. Go to [Google Cloud Console Quotas](https://console.cloud.google.com/iam-admin/quotas)
2. Select your project
3. Filter by "YouTube Data API v3"
4. Find "Queries per day"
5. Select it and click "EDIT QUOTAS"
6. Enter your desired quota (e.g., 100,000 units = ~62 uploads/day)
7. Provide a brief justification (e.g., "Uploading gaming clips to personal channel")
8. Submit

**Notes:**
- ✅ Quota increases are **completely free**
- ✅ Usually approved within **24-48 hours**
- ✅ Many users get 1,000,000+ units approved
- ✅ Be honest about your use case

## YouTube Category Enum

For better code readability, use the `YouTubeCategory` enum instead of numeric IDs:

```python
from youtube_categories import YouTubeCategory

# All available categories
YouTubeCategory.FILM_AND_ANIMATION
YouTubeCategory.AUTOS_AND_VEHICLES
YouTubeCategory.MUSIC
YouTubeCategory.PETS_AND_ANIMALS
YouTubeCategory.SPORTS
YouTubeCategory.TRAVEL_AND_EVENTS
YouTubeCategory.GAMING                    # Popular for clips!
YouTubeCategory.PEOPLE_AND_BLOGS          # Default
YouTubeCategory.COMEDY
YouTubeCategory.ENTERTAINMENT
YouTubeCategory.NEWS_AND_POLITICS
YouTubeCategory.HOWTO_AND_STYLE
YouTubeCategory.EDUCATION
YouTubeCategory.SCIENCE_AND_TECHNOLOGY
YouTubeCategory.NONPROFITS_AND_ACTIVISM

# Usage
yt.upload_video(
    'clip.mp4',
    'My Gaming Clip',
    category_id=YouTubeCategory.GAMING
)

# Get readable name
print(YouTubeCategory.GAMING.name_display)  # "Gaming"
```

### Legacy: Numeric Category IDs

You can still use numeric string IDs if preferred:
- `"1"` - Film & Animation
- `"2"` - Autos & Vehicles
- `"10"` - Music
- `"15"` - Pets & Animals
- `"17"` - Sports
- `"20"` - Gaming
- `"22"` - People & Blogs (default)
- `"23"` - Comedy
- `"24"` - Entertainment
- `"25"` - News & Politics
- `"26"` - Howto & Style
- `"27"` - Education
- `"28"` - Science & Technology

## Troubleshooting

### "Access blocked: [App Name] has not completed the Google verification process" (Error 403)

This means you haven't added yourself as a test user. To fix:

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Select your project
3. Navigate to **"APIs & Services" > "OAuth consent screen"** (at the bottom of the page)
4. In the sidebar, click on **"Audience"**
5. Scroll down to the **"Test users"** section
6. Click **"+ ADD USERS"**
7. Add the email address(es) you want to authenticate with:
   - Your Google account email
   - Any email associated with your YouTube channel(s)
8. Click **"SAVE"**
9. Delete `token.pickle` if it exists
10. Run your script again: `python check_channel.py`

**Alternative:** Click "PUBLISH APP" on the OAuth consent screen to make it available to all your Google accounts (safe for personal projects).

### "Client secrets file not found"
Make sure you've downloaded the OAuth2 credentials from Google Cloud Console and saved them as `client_secrets.json` in the project directory.

### "Access Not Configured"
Ensure that YouTube Data API v3 is enabled in your Google Cloud project.

### "The request cannot be completed because you have exceeded your quota"
YouTube API has daily quotas. Check your quota usage in the Google Cloud Console under "APIs & Services" > "Dashboard". See the quota section below for how to request an increase.

### OAuth2 Authentication Issues
If you encounter authentication issues:
1. Delete the `token.pickle` file
2. Run the script again to re-authenticate
3. Make sure your email is added as a test user (see Error 403 above)

## License

This project is provided as-is for educational and personal use.
