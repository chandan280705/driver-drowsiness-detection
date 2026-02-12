import pygame
import os
import time

def test_audio():
    sound_path = "alarm.mp3"
    print(f"Testing audio playback for: {sound_path}")
    
    if not os.path.exists(sound_path):
        print(f"Error: File {sound_path} not found!")
        return

    try:
        pygame.mixer.init()
        print("Mixer initialized.")
        pygame.mixer.music.load(sound_path)
        print("Music loaded.")
        pygame.mixer.music.play()
        print("Music playing...")
        
        while pygame.mixer.music.get_busy():
            print("Playing...", end='\r')
            pygame.time.Clock().tick(10)
        
        print("\nPlayback finished.")
    except Exception as e:
        print(f"Exception during playback: {e}")

if __name__ == "__main__":
    test_audio()
