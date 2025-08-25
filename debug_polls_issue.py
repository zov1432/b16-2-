#!/usr/bin/env python3
"""
Debug polls music issue
"""

import asyncio
import os
import sys
from motor.motor_asyncio import AsyncIOMotorClient

async def debug_polls_issue():
    """Debug why polls don't have music in API response"""
    
    # Conectar a MongoDB
    client = AsyncIOMotorClient(os.environ.get('MONGO_URL', 'mongodb://localhost:27017'))
    db = client.mediapolls
    
    try:
        print("🔍 Debugging polls music issue...")
        
        # Get ALL polls and see their structure
        all_polls = await db.polls.find({}).to_list(None)
        
        print(f"Total polls in database: {len(all_polls)}")
        
        for poll in all_polls:
            print(f"\n--- Poll: {poll['title'][:40]}... ---")
            print(f"ID: {poll.get('id', poll.get('_id'))}")
            print(f"music_id field exists: {'music_id' in poll}")
            if 'music_id' in poll:
                print(f"music_id value: {poll['music_id']}")
                print(f"music_id type: {type(poll['music_id'])}")
                if poll['music_id'] is None:
                    print("⚠️  music_id is None!")
                elif poll['music_id'] == "":
                    print("⚠️  music_id is empty string!")
                else:
                    print(f"✅ music_id has value: {poll['music_id']}")
            else:
                print("❌ music_id field missing!")
                
            # Show first few fields
            print(f"Fields: {list(poll.keys())[:10]}...")
        
        # Check which polls have null music_id
        null_music_polls = await db.polls.find({"music_id": None}).to_list(None)
        empty_music_polls = await db.polls.find({"music_id": ""}).to_list(None)
        missing_music_polls = await db.polls.find({"music_id": {"$exists": False}}).to_list(None)
        
        print(f"\nPolls with music_id=None: {len(null_music_polls)}")
        print(f"Polls with music_id='': {len(empty_music_polls)}")
        print(f"Polls without music_id field: {len(missing_music_polls)}")
        
        # Let's fix them
        if null_music_polls or empty_music_polls or missing_music_polls:
            print("\n🔧 Fixing polls with missing music...")
            
            from random import choice
            MUSIC_IDS = ['music_trending_1', 'music_trending_2', 'music_trending_3']
            
            # Fix polls with null music_id
            for poll in null_music_polls:
                music_id = choice(MUSIC_IDS)
                await db.polls.update_one(
                    {"_id": poll["_id"]},
                    {"$set": {"music_id": music_id}}
                )
                print(f"✅ Fixed null music_id: {poll['title'][:30]}... -> {music_id}")
            
            # Fix polls with empty music_id
            for poll in empty_music_polls:
                music_id = choice(MUSIC_IDS)
                await db.polls.update_one(
                    {"_id": poll["_id"]},
                    {"$set": {"music_id": music_id}}
                )
                print(f"✅ Fixed empty music_id: {poll['title'][:30]}... -> {music_id}")
            
            # Fix polls without music_id field
            for poll in missing_music_polls:
                music_id = choice(MUSIC_IDS)
                await db.polls.update_one(
                    {"_id": poll["_id"]},
                    {"$set": {"music_id": music_id}}
                )
                print(f"✅ Added music_id field: {poll['title'][:30]}... -> {music_id}")
                
            print("🎉 All polls now have music!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        
    finally:
        client.close()

if __name__ == "__main__":
    asyncio.run(debug_polls_issue())