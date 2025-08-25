#!/usr/bin/env python3
"""
Add music to existing polls that don't have music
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

async def add_music_to_existing_polls():
    """Add music to all existing polls that don't have music"""
    
    # Conectar a MongoDB
    client = AsyncIOMotorClient(os.environ.get('MONGO_URL', 'mongodb://localhost:27017'))
    db = client.mediapolls
    
    try:
        print("🎵 Adding music to existing polls...")
        
        # Get all polls without music
        polls_without_music = await db.polls.find({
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
            result = await db.polls.update_one(
                {"_id": poll["_id"]},
                {"$set": {"music_id": random_music_id}}
            )
            
            if result.modified_count > 0:
                updated_count += 1
                print(f"✅ '{poll['title'][:40]}...' -> {random_music_id}")
            else:
                print(f"❌ Failed to update: {poll['title'][:40]}...")
        
        print(f"\n🎉 Updated {updated_count}/{len(polls_without_music)} polls with music")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        
    finally:
        client.close()

if __name__ == "__main__":
    asyncio.run(add_music_to_existing_polls())