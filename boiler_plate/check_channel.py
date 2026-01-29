"""
Quick script to verify which YouTube channel you're authenticated to
"""

from YouTubeService import YouTubeService


def main():
    """Check which channel is authenticated"""
    print("\n" + "=" * 60)
    print("YOUTUBE CHANNEL VERIFICATION")
    print("=" * 60 + "\n")
    
    try:
        # Initialize service
        print("Authenticating...")
        yt_service = YouTubeService()
        
        # Get channel info
        channel = yt_service.get_my_channel_info()
        
        print("✓ Successfully authenticated!\n")
        print(f"Channel Name:    {channel['title']}")
        print(f"Channel ID:      {channel['channel_id']}")
        print(f"Custom URL:      {channel['custom_url']}")
        print(f"Channel URL:     {channel['url']}")
        print(f"\nSubscribers:     {channel['subscriber_count']}")
        print(f"Total Videos:    {channel['video_count']}")
        print(f"Total Views:     {channel['view_count']}")
        print(f"\nDescription:     {channel['description'][:100]}...")
        
        print("\n" + "=" * 60)
        print("All uploads will go to this channel!")
        print("=" * 60 + "\n")
        
    except FileNotFoundError as e:
        print(f"✗ Error: {e}")
        print("\nMake sure you have 'client_secrets.json' in this directory.")
    except Exception as e:
        print(f"✗ Error: {e}")
        print("\nIf you want to switch channels, delete 'token.pickle' and run again.")


if __name__ == '__main__':
    main()
