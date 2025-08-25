#!/usr/bin/env python3
"""
Check all databases and collections
"""

import asyncio
import os
import sys
from motor.motor_asyncio import AsyncIOMotorClient

async def check_databases():
    """Check all databases and their collections"""
    
    # Conectar a MongoDB
    client = AsyncIOMotorClient(os.environ.get('MONGO_URL', 'mongodb://localhost:27017'))
    
    try:
        print("🔍 Checking all databases...")
        
        # List all databases
        database_names = await client.list_database_names()
        print(f"Databases found: {database_names}")
        
        for db_name in database_names:
            if db_name in ['admin', 'config', 'local']:
                continue
                
            print(f"\n--- Database: {db_name} ---")
            db = client[db_name]
            
            # List collections in this database
            collection_names = await db.list_collection_names()
            print(f"Collections: {collection_names}")
            
            # If there's a polls collection, check it
            if 'polls' in collection_names:
                polls_count = await db.polls.count_documents({})
                print(f"Polls in {db_name}: {polls_count}")
                
                if polls_count > 0:
                    # Get a sample poll
                    sample_poll = await db.polls.find_one({})
                    if sample_poll:
                        print(f"Sample poll title: {sample_poll.get('title', 'No title')}")
                        print(f"Sample poll ID: {sample_poll.get('id', sample_poll.get('_id'))}")
                        print(f"Music ID: {sample_poll.get('music_id', 'No music_id')}")
        
        # Also check what the backend thinks it's using
        print(f"\nBackend should be using: {os.environ.get('MONGO_URL', 'mongodb://localhost:27017')}")
        
        # Check mediapolls database specifically
        mediapolls_db = client.mediapolls
        polls_in_mediapolls = await mediapolls_db.polls.count_documents({})
        print(f"Polls in mediapolls database: {polls_in_mediapolls}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        
    finally:
        client.close()

if __name__ == "__main__":
    asyncio.run(check_databases())