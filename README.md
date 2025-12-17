# Goal: 
An AI model that can recognize which musical notes (A, B, C, etc.) are being played in an audio clip, and generate a transcription of the music.

# This problem = “monophonic pitch tracking”

    Monophonic = one note at a time 
    Polyphonic = chords or multiple notes (that’s harder — for later)

# First milestone:
   Make the model accurately detect the pitch (frequency) of the main note being played frame by frame.

# Packages used:
## librosa:
    librosa is a python package for music and audio analysis. It provides the building blocks necessary to create music information retrieval systems.