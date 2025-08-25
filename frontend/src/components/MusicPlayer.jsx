import React, { useState, useRef, useEffect } from 'react';
import { Play, Pause, Music } from 'lucide-react';
import { useAudio } from '../contexts/AudioContext';

const MusicPlayer = ({ music, isVisible = true, onTogglePlay, className = '' }) => {
  const audioRef = useRef(null);
  const { playAudio, pauseAudio, isPlaying } = useAudio();

  if (!music || !isVisible) {
    return null;
  }

  const isCurrentlyPlaying = isPlaying(music.id);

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

  // Handle audio events
  useEffect(() => {
    if (!audioRef.current) return;

    const handleEnded = () => {
      pauseAudio();
      if (onTogglePlay) {
        onTogglePlay(false);
      }
    };

    const handleError = (e) => {
      console.log('Audio error for', music.title, ':', e);
      pauseAudio();
      if (onTogglePlay) {
        onTogglePlay(false);
      }
    };

    audioRef.current.addEventListener('ended', handleEnded);
    audioRef.current.addEventListener('error', handleError);

    return () => {
      if (audioRef.current) {
        audioRef.current.removeEventListener('ended', handleEnded);
        audioRef.current.removeEventListener('error', handleError);
      }
    };
  }, [music, pauseAudio, onTogglePlay]);

  const handleTogglePlay = async () => {
    if (!music || music.isOriginal || !music.url) {
      return;
    }

    if (!audioRef.current) {
      return;
    }

    try {
      if (isCurrentlyPlaying) {
        pauseAudio();
        if (onTogglePlay) {
          onTogglePlay(false);
        }
      } else {
        const success = await playAudio(music, audioRef.current);
        if (onTogglePlay) {
          onTogglePlay(success);
        }
      }
    } catch (error) {
      console.log('Error toggling audio:', error);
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
            {isCurrentlyPlaying ? (
              <Pause className="w-3 h-3 text-white fill-white" />
            ) : (
              <Play className="w-3 h-3 text-white fill-white ml-0.5" />
            )}
          </div>
          
          {/* Indicador de música activa cuando está reproduciéndose */}
          {isCurrentlyPlaying && (
            <div className="absolute -top-0.5 -right-0.5">
              <div className="w-3 h-3 bg-green-500 rounded-full border-2 border-white shadow-sm animate-pulse" />
            </div>
          )}
        </div>
        
        {/* Animación de ondas cuando está reproduciéndose */}
        {isCurrentlyPlaying && (
          <div className="absolute -inset-2 opacity-60">
            <div className="w-12 h-12 rounded-full border-2 border-white/30 animate-ping" />
          </div>
        )}
      </div>
    </div>
  );
};

export default MusicPlayer;