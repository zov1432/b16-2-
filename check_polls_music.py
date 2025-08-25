#!/usr/bin/env python3
"""
Script para verificar el estado de la música en los polls
"""

import asyncio
import os
import sys
from motor.motor_asyncio import AsyncIOMotorClient

async def check_polls_music():
    """Verificar qué polls tienen música y cuáles no"""
    
    # Conectar a MongoDB
    client = AsyncIOMotorClient(os.environ.get('MONGO_URL', 'mongodb://localhost:27017'))
    db = client.mediapolls
    
    try:
        # Obtener todos los polls
        all_polls = await db.polls.find({}).to_list(None)
        
        print(f"📊 Total de polls encontrados: {len(all_polls)}")
        
        polls_with_music = 0
        polls_without_music = 0
        
        print("\n🎵 Estado de la música en polls:")
        print("-" * 60)
        
        for poll in all_polls[:10]:  # Mostrar solo los primeros 10
            music_id = poll.get('music_id')
            title = poll.get('title', 'Sin título')[:40]
            
            if music_id and music_id != "":
                polls_with_music += 1
                print(f"✅ '{title}' -> {music_id}")
            else:
                polls_without_music += 1
                print(f"❌ '{title}' -> SIN MÚSICA")
        
        if len(all_polls) > 10:
            print(f"... y {len(all_polls) - 10} polls más")
        
        print("-" * 60)
        print(f"📈 Resumen:")
        print(f"   🎵 Con música: {polls_with_music}")
        print(f"   🔇 Sin música: {polls_without_music}")
        print(f"   📊 Total: {len(all_polls)}")
        
        # Si no hay polls con música, vamos a crear algunos de demostración
        if polls_with_music == 0:
            print(f"\n🚀 No hay polls con música. Creando polls de demostración...")
            await create_demo_polls_with_music(db)
        
    except Exception as e:
        print(f"❌ Error: {e}")
        
    finally:
        client.close()

async def create_demo_polls_with_music(db):
    """Crear polls de demostración con música"""
    
    demo_polls = [
        {
            "id": "demo_poll_music_1",
            "title": "¿Qué canción de Morad prefieres?",
            "author_id": "demo_user_1",
            "description": "Vota por tu canción favorita de Morad",
            "options": [
                {
                    "id": "opt_1",
                    "user_id": "demo_user_1",
                    "text": "LA BOTELLA",
                    "votes": 145,
                    "media_type": None,
                    "media_url": None,
                    "mentioned_users": []
                },
                {
                    "id": "opt_2", 
                    "user_id": "demo_user_2",
                    "text": "MOTOROLA",
                    "votes": 98,
                    "media_type": None,
                    "media_url": None,
                    "mentioned_users": []
                }
            ],
            "total_votes": 243,
            "likes": 67,
            "shares": 12,
            "comments_count": 23,
            "music_id": "music_trending_1",  # Morad - LA BOTELLA
            "is_active": True,
            "tags": ["música", "morad", "urbano"],
            "category": "música",
            "is_featured": True,
            "mentioned_users": [],
            "video_playback_settings": None
        },
        {
            "id": "demo_poll_music_2", 
            "title": "Bad Bunny vs Karol G - ¿Quién gana?",
            "author_id": "demo_user_2",
            "description": "La batalla de reggaeton del año",
            "options": [
                {
                    "id": "opt_3",
                    "user_id": "demo_user_3",
                    "text": "Bad Bunny - Un Verano Sin Ti",
                    "votes": 289,
                    "media_type": None,
                    "media_url": None,
                    "mentioned_users": []
                },
                {
                    "id": "opt_4",
                    "user_id": "demo_user_4", 
                    "text": "Karol G - TQG ft. Shakira",
                    "votes": 187,
                    "media_type": None,
                    "media_url": None,
                    "mentioned_users": []
                }
            ],
            "total_votes": 476,
            "likes": 123,
            "shares": 34,
            "comments_count": 89,
            "music_id": "music_trending_2",  # Bad Bunny - Un Verano Sin Ti
            "is_active": True,
            "tags": ["reggaeton", "bad bunny", "karol g"],
            "category": "música",
            "is_featured": True,
            "mentioned_users": [],
            "video_playback_settings": None
        }
    ]
    
    # Crear usuario demo si no existe
    demo_user = {
        "id": "demo_user_1",
        "email": "demo@music.com",
        "username": "music_lover",
        "display_name": "Music Lover",
        "hashed_password": "demo",
        "avatar_url": "https://images.unsplash.com/photo-1493225457124-a3eb161ffa5f?w=100&h=100&fit=crop&crop=center",
        "bio": "Amante de la música urbana",
        "is_verified": True,
        "is_active": True,
        "is_public": True,
        "allow_messages": True
    }
    
    # Insertar usuario demo
    await db.users.update_one(
        {"id": "demo_user_1"},
        {"$set": demo_user},
        upsert=True
    )
    
    # Insertar polls demo
    for poll in demo_polls:
        await db.polls.update_one(
            {"id": poll["id"]},
            {"$set": poll},
            upsert=True
        )
        print(f"✅ Created demo poll: {poll['title']}")
    
    print(f"🎉 Created {len(demo_polls)} demo polls with music!")

if __name__ == "__main__":
    asyncio.run(check_polls_music())