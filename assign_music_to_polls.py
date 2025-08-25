#!/usr/bin/env python3
"""
Script para asignar música a polls existentes que no tienen música
"""

import asyncio
import os
import sys
from motor.motor_asyncio import AsyncIOMotorClient
from random import choice

# Agregar el directorio backend al path
sys.path.append('/app/backend')

# Lista de IDs de música disponibles (coincide con musicLibrary.js del frontend)
MUSIC_IDS = [
    'music_trending_1',      # Morad - LA BOTELLA
    'music_trending_2',      # Bad Bunny - Un Verano Sin Ti  
    'music_trending_3',      # Karol G ft. Shakira - TQG
    'music_reggaeton_1',     # Bad Bunny x Chencho - Me Porto Bonito
    'music_reggaeton_2',     # Karol G - Provenza
    'music_reggaeton_3',     # Feid - FERXXO 100
    'music_reggaeton_4',     # Rosalía - Despechá
    'music_trap_1',          # Quevedo x Bizarrap - BZRP #52
    'music_trap_2',          # FloyyMenor x Cris Mj - GATA ONLY
    'music_trap_3',          # Morad - MOTOROLA
    'music_urbano_esp_1',    # Morad - DURMIENDO EN EL SUELO
    'music_urbano_esp_2',    # Morad - NO TE PIENSO
    'music_urbano_esp_3',    # Morad x RVFV - PELELE
    'music_pop_latino_1',    # Miley Cyrus - Flowers (Remix Latino)
    'music_pop_latino_2',    # Becky G x Karol G - MAMIII
    'music_collab_1',        # Bad Bunny - Tití Me Preguntó
    'music_collab_2',        # Arkano x Morad - LA JUMPA
    'music_classic_urban_1', # Bad Bunny x Jowell & Randy - Safaera
]

async def assign_music_to_polls():
    """Asignar música aleatoria a polls que no tienen música"""
    
    # Conectar a MongoDB
    client = AsyncIOMotorClient(os.environ.get('MONGO_URL', 'mongodb://localhost:27017'))
    db = client.mediapolls
    
    try:
        # Buscar polls que no tienen música asignada
        polls_without_music = await db.polls.find({
            "$or": [
                {"music_id": {"$exists": False}},
                {"music_id": None},
                {"music_id": ""}
            ]
        }).to_list(None)
        
        print(f"🎵 Encontrados {len(polls_without_music)} polls sin música")
        
        if not polls_without_music:
            print("✅ Todos los polls ya tienen música asignada")
            return
        
        # Asignar música aleatoria a cada poll
        updated_count = 0
        for poll in polls_without_music:
            # Elegir música aleatoria
            random_music_id = choice(MUSIC_IDS)
            
            # Actualizar el poll
            result = await db.polls.update_one(
                {"id": poll["id"]},
                {"$set": {"music_id": random_music_id}}
            )
            
            if result.modified_count > 0:
                updated_count += 1
                print(f"✅ Poll '{poll['title'][:50]}...' -> {random_music_id}")
            else:
                print(f"❌ Error actualizando poll: {poll['title'][:50]}...")
        
        print(f"\n🎉 Proceso completado: {updated_count}/{len(polls_without_music)} polls actualizados")
        print("🎵 Todos los polls ahora tienen música asignada!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        
    finally:
        client.close()

if __name__ == "__main__":
    asyncio.run(assign_music_to_polls())