import React, { createContext, useContext, useRef, useState } from 'react';

const AudioContext = createContext();

export const AudioProvider = ({ children }) => {
  const [currentlyPlaying, setCurrentlyPlaying] = useState(null);
  const [isGlobalMuted, setIsGlobalMuted] = useState(false);
  const activeAudioRef = useRef(null);

  const playAudio = async (music, audioElement) => {
    try {
      // Stop any currently playing audio
      if (activeAudioRef.current && activeAudioRef.current !== audioElement) {
        activeAudioRef.current.pause();
        activeAudioRef.current.currentTime = 0;
      }

      // Set new active audio
      activeAudioRef.current = audioElement;
      setCurrentlyPlaying(music);

      // Play the new audio
      if (!isGlobalMuted && music && music.url && !music.isOriginal) {
        await audioElement.play();
        return true;
      }
      
      return false;
    } catch (error) {
      console.log('Error playing audio:', error);
      setCurrentlyPlaying(null);
      return false;
    }
  };

  const stopAudio = () => {
    if (activeAudioRef.current) {
      activeAudioRef.current.pause();
      activeAudioRef.current.currentTime = 0;
      activeAudioRef.current = null;
    }
    setCurrentlyPlaying(null);
  };

  const pauseAudio = () => {
    if (activeAudioRef.current) {
      activeAudioRef.current.pause();
    }
    setCurrentlyPlaying(null);
  };

  const toggleGlobalMute = () => {
    const newMuteState = !isGlobalMuted;
    setIsGlobalMuted(newMuteState);
    
    if (newMuteState && activeAudioRef.current) {
      activeAudioRef.current.pause();
      setCurrentlyPlaying(null);
    }
  };

  const isPlaying = (musicId) => {
    return currentlyPlaying?.id === musicId;
  };

  const value = {
    currentlyPlaying,
    isGlobalMuted,
    playAudio,
    stopAudio,
    pauseAudio,
    toggleGlobalMute,
    isPlaying
  };

  return (
    <AudioContext.Provider value={value}>
      {children}
    </AudioContext.Provider>
  );
};

export const useAudio = () => {
  const context = useContext(AudioContext);
  if (!context) {
    throw new Error('useAudio must be used within an AudioProvider');
  }
  return context;
};