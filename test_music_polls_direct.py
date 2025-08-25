#!/usr/bin/env python3
"""
Test music polls directly from database
"""

import asyncio
import os
import sys
from motor.motor_asyncio import AsyncIOMotorClient

sys.path.append('/app/backend')
from server import get_music_info

async def test_music_polls_direct():
    """Test music in polls directly from database"""
    
    # Conectar a MongoDB
    client = AsyncIOMotorClient(os.environ.get('MONGO_URL', 'mongodb://localhost:27017'))
    db = client.mediapolls
    
    try:
        print("🎵 Testing music in polls directly from database...")
        
        # Get demo polls with music
        demo_polls = await db.polls.find({
            "id": {"$in": ["demo_poll_music_1", "demo_poll_music_2"]}
        }).to_list(None)
        
        print(f"Found {len(demo_polls)} demo polls")
        
        for poll in demo_polls:
            print(f"\n--- {poll['title']} ---")
            print(f"Poll ID: {poll['id']}")
            print(f"Music ID: {poll.get('music_id', 'No music_id')}")
            
            music_id = poll.get('music_id')
            if music_id:
                print(f"Getting music info for: {music_id}")
                music_info = await get_music_info(music_id)
                
                if music_info:
                    print(f"✅ Music info retrieved:")
                    print(f"   Title: {music_info.get('title')}")
                    print(f"   Artist: {music_info.get('artist')}")
                    print(f"   URL: {music_info.get('url')}")
                else:
                    print(f"❌ No music info for ID: {music_id}")
            else:
                print("❌ No music_id in poll")
        
        # Also check ALL polls and their music status
        print("\n=== ALL POLLS MUSIC STATUS ===")
        all_polls = await db.polls.find({}).to_list(None)
        
        music_count = 0
        no_music_count = 0
        
        for poll in all_polls:
            music_id = poll.get('music_id')
            if music_id:
                music_count += 1
                print(f"✅ '{poll['title'][:30]}...' has music: {music_id}")
            else:
                no_music_count += 1
                print(f"❌ '{poll['title'][:30]}...' has no music")
        
        print(f"\nSummary: {music_count} with music, {no_music_count} without music")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        
    finally:
        client.close()

if __name__ == "__main__":
    asyncio.run(test_music_polls_direct())