#!/usr/bin/env python3
"""
Script para crear archivos de audio de demostración para la aplicación TikTok
"""

import os
import subprocess
import sys

def create_silent_mp3(filename, duration_seconds=10):
    """Crear un archivo MP3 silencioso de demostración"""
    output_path = f"/app/frontend/public/music/{filename}"
    
    # Usar ffmpeg para crear un archivo MP3 silencioso
    cmd = [
        "ffmpeg", "-f", "lavfi", "-i", f"anullsrc=r=44100:cl=stereo",
        "-t", str(duration_seconds), "-acodec", "mp3", "-y", output_path
    ]
    
    try:
        subprocess.run(cmd, check=True, capture_output=True)
        print(f"✓ Creado: {filename}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error creando {filename}: {e}")
        return False
    except FileNotFoundError:
        print("✗ ffmpeg no encontrado. Instalando...")
        return False

def install_ffmpeg():
    """Instalar ffmpeg si no está disponible"""
    try:
        subprocess.run(["apt", "update"], check=True, capture_output=True)
        subprocess.run(["apt", "install", "-y", "ffmpeg"], check=True, capture_output=True)
        print("✓ ffmpeg instalado exitosamente")
        return True
    except subprocess.CalledProcessError:
        print("✗ Error instalando ffmpeg")
        return False

def main():
    print("🎵 Creando archivos de audio de demostración...")
    
    # Lista de archivos de música a crear (basados en musicLibrary.js)
    music_files = [
        "morad-la-botella.mp3",
        "bad-bunny-verano.mp3", 
        "karol-g-tqg.mp3",
        "bad-bunny-me-porto-bonito.mp3",
        "karol-g-provenza.mp3",
        "feid-ferxxo-100.mp3",
        "rosalia-despecha.mp3",
        "quevedo-bzrp-52.mp3",
        "floyy-gata-only.mp3",
        "morad-motorola.mp3",
        "morad-durmiendo-suelo.mp3",
        "morad-no-te-pienso.mp3",
        "morad-pelele.mp3",
        "miley-flowers-remix.mp3",
        "becky-g-mamiii.mp3",
        "bad-bunny-titi-me-pregunto.mp3",
        "arkano-morad-la-jumpa.mp3",
        "bad-bunny-safaera.mp3",
        "summer-vibes.mp3",
        "electronic-pulse.mp3"
    ]
    
    # Verificar si ffmpeg está disponible
    try:
        subprocess.run(["ffmpeg", "-version"], check=True, capture_output=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        if not install_ffmpeg():
            print("❌ No se pudo instalar ffmpeg. Creando archivos vacíos...")
            # Crear archivos vacíos como respaldo
            for filename in music_files:
                filepath = f"/app/frontend/public/music/{filename}"
                with open(filepath, 'w') as f:
                    f.write("")
                print(f"✓ Creado archivo vacío: {filename}")
            return
    
    # Crear archivos de audio de demostración
    created = 0
    for filename in music_files:
        if create_silent_mp3(filename, 15):  # 15 segundos cada uno
            created += 1
    
    print(f"\n🎉 Proceso completado: {created}/{len(music_files)} archivos creados")
    print(f"📁 Archivos guardados en: /app/frontend/public/music/")

if __name__ == "__main__":
    main()