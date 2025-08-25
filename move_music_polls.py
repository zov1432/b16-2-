#!/usr/bin/env python3
"""
Move music polls to the correct database and add music to existing polls
"""

import asyncio
import os
import sys
from motor.motor_asyncio import AsyncIOMotorClient
from random import choice

# Lista de IDs de música disponibles
MUSIC_IDS = [
    'music_trending_1',      # Morad - LA BOTELLA
    'music_trending_2',      # Bad Bunny - Un Verano Sin Ti  
    'music_trending_3',      # Karol G ft. Shakira - TQG
    'music_reggaeton_1',     # Bad Bunny x Chencho - Me Porto Bonito
    'music_reggaeton_2',     # Karol G - Provenza
    'music_trap_1',          # Quevedo x Bizarrap - BZRP #52
    'music_trap_3',          # Morad - MOTOROLA
    'music_urbano_esp_1',    # Morad - DURMIENDO EN EL SUELO
]

async def move_and_fix_music_polls():
    """Move music polls and add music to all polls in social_media_app"""
    
    # Conectar a MongoDB
    client = AsyncIOMotorClient(os.environ.get('MONGO_URL', 'mongodb://localhost:27017'))
    
    try:
        print("🔄 Moving music polls to correct database...")
        
        # Get databases
        mediapolls_db = client.mediapolls
        social_media_db = client.social_media_app
        
        # Get polls from mediapolls database (the ones with music)
        music_polls = await mediapolls_db.polls.find({}).to_list(None)
        print(f"Found {len(music_polls)} polls with music in mediapolls database")
        
        # Insert them into social_media_app database
        if music_polls:
            await social_media_db.polls.insert_many(music_polls)
            print(f"✅ Moved {len(music_polls)} music polls to social_media_app database")
        
        # Now add music to existing polls in social_media_app that don't have music
        print("\n🎵 Adding music to existing polls in social_media_app...")
        
        # Find polls without music in social_media_app
        polls_without_music = await social_media_db.polls.find({
            "$or": [
                {"music_id": {"$exists": False}},
                {"music_id": None},
                {"music_id": ""}
            ]
        }).to_list(None)
        
        print(f"Found {len(polls_without_music)} polls without music")
        
        updated_count = 0
        for poll in polls_without_music:
            # Choose random music
            random_music_id = choice(MUSIC_IDS)
            
            # Update the poll
            result = await social_media_db.polls.update_one(
                {"_id": poll["_id"]},
                {"$set": {"music_id": random_music_id}}
            )
            
            if result.modified_count > 0:
                updated_count += 1
                title = poll.get('title', 'No title')[:40]
                print(f"✅ '{title}...' -> {random_music_id}")
            else:
                print(f"❌ Failed to update: {poll.get('title', 'Unknown')[:40]}...")
        
        print(f"\n🎉 Updated {updated_count} polls with music!")
        
        # Verify final state
        total_polls = await social_media_db.polls.count_documents({})
        polls_with_music = await social_media_db.polls.count_documents({"music_id": {"$exists": True, "$ne": None, "$ne": ""}})
        
        print(f"\nFinal state in social_media_app:")
        print(f"Total polls: {total_polls}")
        print(f"Polls with music: {polls_with_music}")
        
        if polls_with_music == total_polls:
            print("🎉 All polls now have music!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        
    finally:
        client.close()

if __name__ == "__main__":
    asyncio.run(move_and_fix_music_polls())