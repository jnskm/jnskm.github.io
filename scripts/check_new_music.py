#!/usr/bin/env python3
"""
Check for new music releases on YouTube and create Jekyll music entries.

This script:
1. Uses the YouTube Data API to fetch ALL videos from a playlist
2. Compares against previously tracked videos AND existing _music/ files
3. Creates new _music/ entries for any new videos, or adds the video to the page
   that the song already has (songs released on Spotify before YouTube)
4. Fills empty streaming links on all song pages (streaming_links.py)
"""

import os
import re
import json
from datetime import datetime
from pathlib import Path
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError
from io import BytesIO
from slugify import slugify

from streaming_links import fill_links, set_link, title_key

# PIL is optional - if not available, thumbnails won't be downloaded
try:
    from PIL import Image
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False
    print("Warning: PIL/Pillow not installed. Thumbnails will not be downloaded.")

# Configuration
REPO_ROOT = Path(__file__).parent.parent
MUSIC_DIR = REPO_ROOT / '_music'
IMAGES_DIR = REPO_ROOT / 'assets' / 'images' / 'music'
TRACKER_FILE = REPO_ROOT / '.music-tracker.json'

# Cover image settings
COVER_IMAGE_MAX_SIZE = 1080  # Maximum output size (won't upscale beyond source)
COVER_IMAGE_MIN_SIZE = 480   # Minimum acceptable size (below this, skip download)

# YouTube playlist ID - only videos in this playlist will be added to the site
YOUTUBE_PLAYLIST_ID = os.environ.get('YOUTUBE_PLAYLIST_ID', 'PLyxPXRjXeZFtRQQdEXH_pMndVzNPRDqkO')

# YouTube Data API key (required for full playlist access)
YOUTUBE_API_KEY = os.environ.get('YOUTUBE_API_KEY', '')

# YouTube Data API endpoints
YOUTUBE_API_PLAYLIST_ITEMS = 'https://www.googleapis.com/youtube/v3/playlistItems'
YOUTUBE_API_VIDEOS = 'https://www.googleapis.com/youtube/v3/videos'





def clean_title(title: str) -> str:
    """
    Clean up YouTube video title for display on the website.

    Removes:
    - "Christian Songs - " prefix
    - " (inspired by ...)" suffix
    """
    # Remove "Christian Songs - " prefix (case insensitive)
    cleaned = re.sub(r'^Christian Songs\s*[-–—]\s*', '', title, flags=re.IGNORECASE)

    # Remove " (inspired by ...)" suffix
    cleaned = re.sub(r'\s*\(inspired by [^)]+\)\s*$', '', cleaned, flags=re.IGNORECASE)

    return cleaned.strip()


def get_video_durations(video_ids: list[str], api_key: str) -> dict[str, int]:
    """
    Fetch video durations for a list of video IDs.
    Returns a dict mapping video_id -> duration in seconds.
    """
    durations = {}

    # Process in batches of 50 (API limit)
    for i in range(0, len(video_ids), 50):
        batch = video_ids[i:i+50]
        ids_param = ','.join(batch)

        url = (
            f"{YOUTUBE_API_VIDEOS}"
            f"?part=contentDetails"
            f"&id={ids_param}"
            f"&key={api_key}"
        )

        try:
            req = Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urlopen(req, timeout=30) as response:
                data = json.loads(response.read().decode('utf-8'))

            for item in data.get('items', []):
                video_id = item.get('id')
                duration_str = item.get('contentDetails', {}).get('duration', 'PT0S')

                # Parse ISO 8601 duration (e.g., "PT4M13S" -> 253 seconds)
                duration_seconds = parse_iso_duration(duration_str)
                durations[video_id] = duration_seconds

        except (URLError, HTTPError, json.JSONDecodeError) as e:
            raise SystemExit(f"::error::YouTube duration request failed: {e}")

    return durations


def parse_iso_duration(duration: str) -> int:
    """
    Parse ISO 8601 duration format (e.g., "PT4M13S") to seconds.
    """
    match = re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', duration)
    if not match:
        return 0

    hours = int(match.group(1) or 0)
    minutes = int(match.group(2) or 0)
    seconds = int(match.group(3) or 0)

    return hours * 3600 + minutes * 60 + seconds


def filter_duplicates_keep_longest(videos: list[dict], durations: dict[str, int]) -> list[dict]:
    """
    When multiple videos have the same cleaned title, keep only the longest one.
    This filters out YouTube Shorts in favor of full songs.
    """
    # Group videos by cleaned title
    by_title = {}
    for video in videos:
        # "God's Got Me" and "God’s Got Me" are one song, as in add_video_to_existing_page.
        cleaned = title_key(clean_title(video['title'])) or video['video_id']
        if cleaned not in by_title:
            by_title[cleaned] = []
        by_title[cleaned].append(video)

    # For each title, keep only the longest video
    filtered = []
    for cleaned_title, title_videos in by_title.items():
        if len(title_videos) == 1:
            filtered.append(title_videos[0])
        else:
            # Find the longest video
            longest = max(title_videos, key=lambda v: durations.get(v['video_id'], 0))
            duration = durations.get(longest['video_id'], 0)

            # Log what we're doing
            other_ids = [v['video_id'] for v in title_videos if v['video_id'] != longest['video_id']]
            print(f"  Duplicate title '{cleaned_title}': keeping {longest['video_id']} ({duration}s), skipping {other_ids}")

            filtered.append(longest)

    return filtered


def fetch_playlist_videos_api(playlist_id: str, api_key: str) -> list[dict]:
    """
    Fetch ALL videos from a YouTube playlist using the Data API.
    This overcomes the 15-video limit of RSS feeds.

    Returns a list of video entries with metadata.
    """
    if not api_key:
        print("Error: YOUTUBE_API_KEY environment variable not set")
        print("Please add your YouTube Data API key to GitHub Secrets")
        return []

    videos = []
    next_page_token = None

    while True:
        # Build API URL
        url = (
            f"{YOUTUBE_API_PLAYLIST_ITEMS}"
            f"?part=snippet,contentDetails"
            f"&playlistId={playlist_id}"
            f"&maxResults=50"  # Maximum allowed per request
            f"&key={api_key}"
        )

        if next_page_token:
            url += f"&pageToken={next_page_token}"

        try:
            req = Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urlopen(req, timeout=30) as response:
                data = json.loads(response.read().decode('utf-8'))

            # Process each item in the response
            for item in data.get('items', []):
                snippet = item.get('snippet', {})
                content_details = item.get('contentDetails', {})

                video_id = content_details.get('videoId') or snippet.get('resourceId', {}).get('videoId')

                if not video_id:
                    continue

                # Get the best available thumbnail
                thumbnails = snippet.get('thumbnails', {})
                thumbnail = ''
                for quality in ['maxres', 'standard', 'high', 'medium', 'default']:
                    if quality in thumbnails:
                        thumbnail = thumbnails[quality].get('url', '')
                        break

                videos.append({
                    'video_id': video_id,
                    'title': snippet.get('title', ''),
                    'published': snippet.get('publishedAt', ''),
                    'description': snippet.get('description', ''),
                    'thumbnail': thumbnail,
                    'youtube_url': f'https://www.youtube.com/watch?v={video_id}',
                    'youtube_music_url': f'https://music.youtube.com/watch?v={video_id}',
                })

            # Check for more pages
            next_page_token = data.get('nextPageToken')
            if not next_page_token:
                break

        except (URLError, HTTPError, json.JSONDecodeError) as e:
            raise SystemExit(f"::error::YouTube playlist request failed: {e}")

    return videos


def get_existing_video_ids() -> set[str]:
    """
    Scan existing _music/ files to extract video IDs already on the site.
    This prevents duplicates even if the tracker file is missing.
    """
    video_ids = set()

    if not MUSIC_DIR.exists():
        return video_ids

    # Patterns to match YouTube video IDs in various URL formats
    patterns = [
        r'youtu\.be/([a-zA-Z0-9_-]{11})',
        r'youtube\.com/watch\?v=([a-zA-Z0-9_-]{11})',
        r'music\.youtube\.com/watch\?v=([a-zA-Z0-9_-]{11})',
    ]

    for filepath in MUSIC_DIR.glob('*.md'):
        if filepath.name.startswith('_'):  # Skip templates
            continue
        try:
            content = filepath.read_text()
            for pattern in patterns:
                matches = re.findall(pattern, content)
                video_ids.update(matches)
        except Exception as e:
            print(f"Warning: Could not read {filepath}: {e}")

    return video_ids


def download_and_resize_thumbnail(video_id: str, slug: str) -> bool:
    """
    Download YouTube thumbnail and save as square album art.

    NEVER upscales to avoid blurry images:
    - If source >= max size: downscale to max size
    - If source >= min size: keep original size (no scaling)
    - If source < min size: skip (too small, would be blurry)

    Returns True if successful, False otherwise.
    """
    if not PIL_AVAILABLE:
        print(f"  Skipping thumbnail download (PIL not available)")
        return False

    # Ensure images directory exists
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)

    output_path = IMAGES_DIR / f'{slug}.png'

    # Skip if image already exists
    if output_path.exists():
        print(f"  Cover image already exists: {output_path.name}")
        return True

    # Try different thumbnail qualities (highest first)
    thumbnail_urls = [
        f'https://img.youtube.com/vi/{video_id}/maxresdefault.jpg',
        f'https://img.youtube.com/vi/{video_id}/sddefault.jpg',
        f'https://img.youtube.com/vi/{video_id}/hqdefault.jpg',
    ]

    best_image = None
    best_size = 0

    for url in thumbnail_urls:
        try:
            req = Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urlopen(req, timeout=30) as response:
                if response.status != 200:
                    continue

                image_data = response.read()

                # Check if image is too small (placeholder detection)
                if len(image_data) < 5000:
                    continue

                img = Image.open(BytesIO(image_data))

                if img.mode in ('RGBA', 'P'):
                    img = img.convert('RGB')

                width, height = img.size
                crop_size = min(width, height)

                if crop_size >= COVER_IMAGE_MIN_SIZE:
                    best_image = img
                    best_size = crop_size
                    break

        except (URLError, HTTPError):
            continue
        except Exception as e:
            print(f"  Error processing thumbnail from {url}: {e}")
            continue

    if best_image is None or best_size < COVER_IMAGE_MIN_SIZE:
        size_info = f"{best_size}x{best_size}" if best_size > 0 else "none found"
        print(f"  Skipping thumbnail: too small ({size_info}, need at least {COVER_IMAGE_MIN_SIZE}x{COVER_IMAGE_MIN_SIZE})")
        print(f"  You'll need to manually add a cover image for this track.")
        return False

    # Crop to center square
    width, height = best_image.size
    if width > height:
        left = (width - height) // 2
        best_image = best_image.crop((left, 0, left + height, height))
    elif height > width:
        top = (height - width) // 2
        best_image = best_image.crop((0, top, width, top + width))

    # Determine output size
    current_size = best_image.size[0]
    if current_size > COVER_IMAGE_MAX_SIZE:
        output_size = COVER_IMAGE_MAX_SIZE
        best_image = best_image.resize((output_size, output_size), Image.Resampling.LANCZOS)
        print(f"  Downloaded cover image: {output_path.name} ({output_size}x{output_size}, downscaled from {current_size})")
    else:
        output_size = current_size
        print(f"  Downloaded cover image: {output_path.name} ({output_size}x{output_size})")

    best_image.save(output_path, 'PNG', optimize=True)
    return True


def load_tracked_videos() -> set[str]:
    """Load the set of video IDs we've already processed."""
    if TRACKER_FILE.exists():
        with open(TRACKER_FILE, 'r') as f:
            data = json.load(f)
            return set(data.get('processed_videos', []))
    return set()


def save_tracked_videos(video_ids: set[str]):
    """Save the set of processed video IDs."""
    with open(TRACKER_FILE, 'w') as f:
        json.dump({
            'processed_videos': sorted(video_ids),
        }, f, indent=2)


def extract_bible_verse(description: str) -> str:
    """
    Extract Bible verse from YouTube video description.
    Looks for content after "## Bible Verse" marker.
    Returns the Bible verse text, or empty string if not found.
    """
    if not description:
        return ""

    # Look for ## Bible Verse section
    match = re.search(r'##\s*Bible Verse\s*\n(.*?)(?=\n##|\Z)', description, re.DOTALL | re.IGNORECASE)
    if match:
        verse_text = match.group(1).strip()
        # Clean up: remove links and timestamps
        lines = []
        for line in verse_text.split('\n'):
            line = line.strip()
            if line.startswith('http://') or line.startswith('https://'):
                continue
            if re.match(r'^\d+:\d+', line):
                continue
            lines.append(line)
        return '\n'.join(lines).strip()

    return ""


def other_reference(video_title: str, page_text: str) -> bool:
    """True when title and page name different Bible chapters: two songs with one title."""
    named = re.search(r'\(inspired by (.+?\d+)(?=[:)])', video_title, re.IGNORECASE)
    on_page = re.search(r'^## Bible Verse\s*\n+(?!\()(.+?\d+)(?=[:\s])', page_text, re.M)
    return bool(named and on_page and named.group(1).casefold() != on_page.group(1).casefold())


def add_video_to_existing_page(video: dict) -> bool:
    """
    Put the video link on a page that has the same title and no YouTube link.
    Returns False when there is no such page.
    """
    key = title_key(clean_title(video['title']))
    for path in sorted(MUSIC_DIR.glob('[!_]*.md')):
        text = path.read_text(encoding='utf-8')
        title = re.search(r'^title:\s*"?(.*?)"?\s*$', text, re.M)
        if key and title and title_key(title.group(1)) == key and not other_reference(video['title'], text):
            new = set_link(text, 'youtube', f'https://youtu.be/{video["video_id"]}')
            if new != text:
                path.write_text(new, encoding='utf-8')
                print(f"Added the video to {path.name}")
                return True
    return False


def create_music_entry(video: dict) -> Path:
    """
    Create a Jekyll music entry file for a video.
    Also downloads and resizes the YouTube thumbnail as cover art.
    Returns the path to the created file.

    Generated files match the template structure with:
    - Full front matter (all streaming platform fields)
    - ## Bible Verse section (from YouTube description)
    - ## Inspiration section (placeholder)
    - ## Lyrics section (placeholder)
    - ## Listen On heading (the layout prints the links)
    """
    # Clean the title for display
    display_title = clean_title(video['title'])

    # Generate a slug for the filename (use cleaned title)
    slug = slugify(display_title, max_length=50) or video['video_id'].lower()

    # Parse the published date
    pub_date = datetime.now()
    if video['published']:
        try:
            # Handle ISO format with timezone
            published = video['published'].replace('Z', '+00:00')
            pub_date = datetime.fromisoformat(published)
        except ValueError:
            pass

    date_str = pub_date.strftime('%Y-%m-%d')
    youtube_short_url = f'https://youtu.be/{video["video_id"]}'
    youtube_music_url = f'https://music.youtube.com/watch?v={video["video_id"]}'

    # Download and resize the thumbnail
    has_cover = download_and_resize_thumbnail(video['video_id'], slug)

    # Extract Bible verse from YouTube description
    # Braces are escaped so that Jekyll does not run them as Liquid code.
    bible_verse = extract_bible_verse(video.get('description', '')).replace('{', '&#123;')

    # Build the file content matching the template structure
    content_lines = [
        '---',
        # A JSON string is a valid YAML string, so quotes and backslashes are safe.
        f'title: {json.dumps(display_title, ensure_ascii=False)}',
        f'date: {date_str}',
        *([f'cover_image: "/assets/images/music/{slug}.png"'] if has_cover else []),
        '# Recommended image dimensions: 1000x1000px (1:1 aspect ratio, square)',
        '# This ensures optimal display and fast loading on all devices',
        '# File size should be under 500KB for best performance',
        f'youtube: "{youtube_short_url}"',
        f'youtube_music: "{youtube_music_url}"',
        'spotify: ""',
        'apple_music: ""',
        'amazon_music: ""',
        '---',
    ]

    # Add Bible Verse section
    content_lines.append('## Bible Verse')
    if bible_verse:
        content_lines.append(bible_verse)
    else:
        content_lines.append('(Add Bible verse here)')
    content_lines.append('')

    # Add Inspiration section (placeholder - to be filled manually)
    content_lines.append('## Inspiration')
    content_lines.append('')
    content_lines.append('(Add inspiration and background for this song)')
    content_lines.append('')

    # Add Lyrics section (placeholder - to be filled manually)
    # Uses <pre> for formatting and <span> for section headers styled with Courier Prime Code
    content_lines.append('## Lyrics')
    content_lines.append('<pre class="lyrics-content">')
    content_lines.append('<span class="lyrics-section-header">[Verse 1]</span>')
    content_lines.append('(Add lyrics here)')
    content_lines.append('')
    content_lines.append('<span class="lyrics-section-header">[Chorus]</span>')
    content_lines.append('(Add lyrics here)')
    content_lines.append('</pre>')
    content_lines.append('')

    # The layout prints the links from the front matter under this heading.
    content_lines.append('## Listen On')
    content_lines.append('')

    # Write the file
    filename = f'{slug}.md'
    filepath = MUSIC_DIR / filename

    # Handle duplicate filenames
    counter = 1
    while filepath.exists():
        filename = f'{slug}-{counter}.md'
        filepath = MUSIC_DIR / filename
        counter += 1

    with open(filepath, 'w') as f:
        f.write('\n'.join(content_lines))

    print(f"Created: {filepath}")

    return filepath


def set_github_output(name: str, value: str):
    """Set a GitHub Actions output variable."""
    output_file = os.environ.get('GITHUB_OUTPUT')
    if output_file:
        with open(output_file, 'a') as f:
            f.write(f'{name}={value}\n')
    else:
        print(f"Output: {name}={value}")


def main():
    print(f"Checking for new music from YouTube playlist: {YOUTUBE_PLAYLIST_ID}")

    # Check for API key
    if not YOUTUBE_API_KEY:
        print("\n" + "="*60)
        print("ERROR: YouTube API key not configured!")
        print("="*60)
        print("\nTo fix this:")
        print("1. Go to https://console.cloud.google.com/")
        print("2. Create a project and enable YouTube Data API v3")
        print("3. Create an API key")
        print("4. Add it as a GitHub Secret named YOUTUBE_API_KEY")
        print("\nSee docs/MUSIC-AUTOMATION.md for detailed instructions.")
        print("="*60 + "\n")
        raise SystemExit(1)

    # Ensure music directory exists
    MUSIC_DIR.mkdir(parents=True, exist_ok=True)

    # Fetch ALL videos from playlist using the API
    print("Fetching YouTube playlist via Data API...")
    videos = fetch_playlist_videos_api(YOUTUBE_PLAYLIST_ID, YOUTUBE_API_KEY)
    print(f"Found {len(videos)} videos in playlist")

    if not videos:
        raise SystemExit("::error::The YouTube playlist is empty")

    # A private or deleted video has no real title. Skip it and leave it out of the
    # tracker, so it is imported when it becomes public.
    videos = [v for v in videos if v['title'] not in ('Private video', 'Deleted video')]

    # Fetch video durations to filter out shorts
    print("Fetching video durations...")
    video_ids = [v['video_id'] for v in videos]
    durations = get_video_durations(video_ids, YOUTUBE_API_KEY)

    # Filter duplicates (keep longest version of each song)
    print("Filtering duplicates (keeping full songs over shorts)...")
    videos = filter_duplicates_keep_longest(videos, durations)
    print(f"After filtering: {len(videos)} unique songs")

    # Load previously tracked videos
    tracked = load_tracked_videos()
    print(f"\nPreviously tracked in tracker file: {len(tracked)} videos")

    # Also check existing _music/ files to avoid duplicates
    existing = get_existing_video_ids()
    print(f"Found in existing _music/ files: {len(existing)} videos")

    # Combine both sets
    already_processed = tracked | existing

    # Find new videos. A new ID is tracked only after its page exists.
    new_videos = [v for v in videos if v['video_id'] not in already_processed]
    tracked |= {v['video_id'] for v in videos} & already_processed

    print(f"New music videos to add: {len(new_videos)}")

    # Create entries for new videos
    created_titles = []
    failed = False
    for video in new_videos:
        try:
            if not add_video_to_existing_page(video):
                create_music_entry(video)
            created_titles.append(clean_title(video['title']))
            tracked.add(video['video_id'])
        except Exception as e:
            failed = True
            print(f"::error::Could not create a page for '{video['title']}': {e}")
    save_tracked_videos(tracked)

    # Fill empty streaming links on every song page, new and old.
    linked, warnings = fill_links()
    print(f"Added streaming links to {len(linked)} song page(s):", *linked)
    for warning in warnings:
        print(f"::warning::{warning}")

    # The workflow commits whatever changed. These outputs supply the commit message
    # and make the job fail after the commit when a page could not be created.
    titles = ' '.join(', '.join(created_titles).split())[:100]
    set_github_output('titles', titles or 'streaming links and tracking data')
    set_github_output('failed', str(failed).lower())


if __name__ == '__main__':
    main()
