import librosa
import numpy as np
import matplotlib.pyplot as plt
import os

wav_files = [
    "audio/cmaj7_piano_C_velocity_down.wav",
    "audio/cmaj7_piano_E_velocity_down.wav",
    "audio/cmaj7_piano_G_velocity_down.wav"
]


chord_templates = {
    "C":      [1,0,0,0,1,0,0,1,0,0,0,0],
    "C:maj7": [1,0,0,0,1,0,0,1,0,0,0,1],
}

def similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

for wav_path in wav_files:
    y, sr = librosa.load(wav_path, sr=None)
    chroma = librosa.feature.chroma_cqt(y=y, sr=sr)
    chroma_mean = np.mean(chroma, axis=1)

    results = {}
    for chord, template in chord_templates.items():
        results[chord] = similarity(chroma_mean, np.array(template))

    print(wav_path)
    for chord, score in results.items():
        print(chord, score)
    print("predicted chord:", max(results, key=results.get))
    print("chroma shape:", chroma.shape)
    print("chroma mean (per pitch class):", chroma_mean)
    print()


    pitch_classes = ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
    plt.bar(pitch_classes, chroma_mean)
    title_name = os.path.basename(wav_path).replace(".wav","")
    plt.title(f'Chroma Mean for {title_name}')
    plt.ylabel('Normalized Energy')
    plt.savefig(f'figures/{title_name}.png')
    plt.close()