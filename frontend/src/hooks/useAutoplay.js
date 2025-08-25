import { useEffect, useRef, useState } from 'react';
import useIntersectionObserver from './useIntersectionObserver';
import { useAudio } from '../contexts/AudioContext';

const useAutoplay = (music, enabled = true) => {
  const audioRef = useRef(null);
  const { elementRef, isIntersecting } = useIntersectionObserver({
    threshold: 0.6 // Play when 60% visible
  });
  const { playAudio, pauseAudio, isPlaying } = useAudio();
  const [hasUserInteracted, setHasUserInteracted] = useState(false);

  const isCurrentlyPlaying = isPlaying(music?.id);

  // Track user interaction for autoplay policy
  useEffect(() => {
    const handleInteraction = () => setHasUserInteracted(true);
    
    document.addEventListener('click', handleInteraction, { once: true });
    document.addEventListener('touchstart', handleInteraction, { once: true });
    
    return () => {
      document.removeEventListener('click', handleInteraction);
      document.removeEventListener('touchstart', handleInteraction);
    };
  }, []);

  // Initialize audio element
  useEffect(() => {
    if (music && music.url && !music.isOriginal && audioRef.current) {
      audioRef.current.src = music.url;
      audioRef.current.load();
      audioRef.current.volume = 0.7;
      
      // Make audio loop for TikTok-style experience
      audioRef.current.loop = true;
      
      // Mute initially to comply with autoplay policies
      audioRef.current.muted = !hasUserInteracted;
    }
  }, [music, hasUserInteracted]);

  // Auto play/pause based on viewport visibility
  useEffect(() => {
    if (!enabled || !music || music.isOriginal || !audioRef.current) return;

    const handleAutoplay = async () => {
      try {
        if (isIntersecting && hasUserInteracted) {
          // Element is visible and we have user interaction - play
          await playAudio(music, audioRef.current);
        } else if (!isIntersecting && isCurrentlyPlaying) {
          // Element is not visible and was playing - pause
          pauseAudio();
        }
      } catch (error) {
        console.log('Autoplay error:', error);
        // Autoplay blocked, wait for user interaction
      }
    };

    const timeoutId = setTimeout(handleAutoplay, 100); // Small delay to avoid rapid triggers

    return () => clearTimeout(timeoutId);
  }, [isIntersecting, hasUserInteracted, enabled, music, playAudio, pauseAudio, isCurrentlyPlaying]);

  // Handle audio events
  useEffect(() => {
    const audio = audioRef.current;
    if (!audio) return;

    const handleError = () => {
      console.log('Audio error for:', music?.title);
    };

    const handleCanPlay = () => {
      // Audio is ready to play
      if (isIntersecting && hasUserInteracted && !isCurrentlyPlaying) {
        playAudio(music, audio);
      }
    };

    audio.addEventListener('error', handleError);
    audio.addEventListener('canplaythrough', handleCanPlay);

    return () => {
      audio.removeEventListener('error', handleError);
      audio.removeEventListener('canplaythrough', handleCanPlay);
    };
  }, [music, isIntersecting, hasUserInteracted, playAudio, isCurrentlyPlaying]);

  const manualPlay = async () => {
    if (!audioRef.current || !music || music.isOriginal) return;

    try {
      // Unmute for manual play
      audioRef.current.muted = false;
      setHasUserInteracted(true);
      
      if (isCurrentlyPlaying) {
        pauseAudio();
      } else {
        await playAudio(music, audioRef.current);
      }
    } catch (error) {
      console.log('Manual play error:', error);
    }
  };

  return {
    elementRef,
    audioRef,
    isIntersecting,
    isPlaying: isCurrentlyPlaying,
    manualPlay,
    hasUserInteracted
  };
};

export default useAutoplay;