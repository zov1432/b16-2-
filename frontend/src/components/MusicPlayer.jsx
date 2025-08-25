import React, { useState, useRef, useEffect } from 'react';
import { Play, Pause, Music } from 'lucide-react';

const MusicPlayer = ({ music, isVisible = true, onTogglePlay, className = '' }) => {
  const [isPlaying, setIsPlaying] = useState(false);
  const audioRef = useRef(null);

  if (!music || !isVisible) {
    return null;
  }

  // Initialize audio element when music changes
  useEffect(() => {
    if (music && music.url && !music.isOriginal) {
      if (audioRef.current) {
        audioRef.current.src = music.url;
        audioRef.current.load();
        audioRef.current.volume = 0.5; // Set volume to 50%
      }
    }
  }, [music]);

  // Handle play/pause state changes
  useEffect(() => {
    if (!audioRef.current) return;

    const handleCanPlay = () => {
      console.log('Audio can play:', music.title);
    };

    const handleError = (e) => {
      console.log('Audio error for', music.title, ':', e);
      // If audio fails to load, don't show error to user, just disable playing
      setIsPlaying(false);
    };

    const handleEnded = () => {
      setIsPlaying(false);
      if (onTogglePlay) {
        onTogglePlay(false);
      }
    };

    audioRef.current.addEventListener('canplay', handleCanPlay);
    audioRef.current.addEventListener('error', handleError);
    audioRef.current.addEventListener('ended', handleEnded);

    return () => {
      if (audioRef.current) {
        audioRef.current.removeEventListener('canplay', handleCanPlay);
        audioRef.current.removeEventListener('error', handleError);
        audioRef.current.removeEventListener('ended', handleEnded);
      }
    };
  }, [music, onTogglePlay]);

  const handleTogglePlay = async () => {
    if (!music || music.isOriginal || !music.url) {
      return;
    }

    if (!audioRef.current) {
      return;
    }

    try {
      if (isPlaying) {
        audioRef.current.pause();
        setIsPlaying(false);
        if (onTogglePlay) {
          onTogglePlay(false);
        }
      } else {
        // Stop any other audio that might be playing
        const allAudioElements = document.querySelectorAll('audio');
        allAudioElements.forEach(audio => {
          if (audio !== audioRef.current) {
            audio.pause();
          }
        });

        await audioRef.current.play();
        setIsPlaying(true);
        if (onTogglePlay) {
          onTogglePlay(true);
        }
      }
    } catch (error) {
      console.log('Error playing audio:', error);
      setIsPlaying(false);
      if (onTogglePlay) {
        onTogglePlay(false);
      }
    }
  };

  return (
    <div className={`flex-shrink-0 ${className}`}>
      {/* Hidden audio element for actual playback */}
      {music && music.url && !music.isOriginal && (
        <audio 
          ref={audioRef} 
          preload="metadata"
          style={{ display: 'none' }}
        />
      )}

      {/* Reproductor compacto estilo TikTok */}
      <div 
        onClick={handleTogglePlay}
        className="relative cursor-pointer group"
      >
        {/* Container con imagen de fondo */}
        <div className="relative w-8 h-8 rounded-full overflow-hidden bg-white/20 backdrop-blur-sm border border-white/30 shadow-lg">
          {music.cover ? (
            <img 
              src={music.cover} 
              alt={music.title}
              className="w-full h-full object-cover"
            />
          ) : (
            <div className="w-full h-full bg-gradient-to-br from-purple-500 to-pink-500 flex items-center justify-center">
              <Music className="w-4 h-4 text-white" />
            </div>
          )}
          
          {/* Overlay de reproducción */}
          <div className="absolute inset-0 bg-black/40 flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity duration-200">
            {isPlaying ? (
              <Pause className="w-3 h-3 text-white fill-white" />
            ) : (
              <Play className="w-3 h-3 text-white fill-white ml-0.5" />
            )}
          </div>
          
          {/* Indicador de música activa cuando está reproduciéndose */}
          {isPlaying && (
            <div className="absolute -top-0.5 -right-0.5">
              <div className="w-3 h-3 bg-green-500 rounded-full border-2 border-white shadow-sm animate-pulse" />
            </div>
          )}
        </div>
        
        {/* Animación de ondas cuando está reproduciéndose */}
        {isPlaying && (
          <div className="absolute -inset-2 opacity-60">
            <div className="w-12 h-12 rounded-full border-2 border-white/30 animate-ping" />
          </div>
        )}
      </div>
    </div>
  );
};

export default MusicPlayer;