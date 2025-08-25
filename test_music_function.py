#!/usr/bin/env python3
"""
Test get_music_info function
"""

import asyncio
import os
import sys
sys.path.append('/app/backend')

from server import get_music_info

async def test_music_function():
    """Test the get_music_info function"""
    
    print("🎵 Testing get_music_info function...")
    
    # Test with valid music ID
    music_id = "music_trending_1"
    print(f"\nTesting with music_id: {music_id}")
    
    music_info = await get_music_info(music_id)
    
    if music_info:
        print("✅ Music info retrieved successfully!")
        print(f"Title: {music_info.get('title')}")
        print(f"Artist: {music_info.get('artist')}")
        print(f"URL: {music_info.get('url')}")
        print(f"Category: {music_info.get('category')}")
    else:
        print("❌ No music info returned")
    
    # Test with invalid music ID
    print(f"\nTesting with invalid music_id: 'invalid_id'")
    music_info_invalid = await get_music_info("invalid_id")
    
    if music_info_invalid is None:
        print("✅ Correctly returns None for invalid music_id")
    else:
        print("❌ Should return None for invalid music_id")

if __name__ == "__main__":
    asyncio.run(test_music_function())