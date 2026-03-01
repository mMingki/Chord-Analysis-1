import librosa
import numpy as np

y, sr = librosa.load("audio/cmaj7_piano_B_velocity_down.wav", sr=None)

chroma = librosa.feature.chroma_cqt(y=y, sr=sr)

chroma_mean = np.mean(chroma, axis=1)


chord_templates = {
    "C":      [1,0,0,0,1,0,0,1,0,0,0,0],
    "C:maj7": [1,0,0,0,1,0,0,1,0,0,0,1],
}

def similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

results = {}
for chord, template in chord_templates.items():
    results[chord] = similarity(chroma_mean, np.array(template))


for chord, score in results.items():
    print(chord, score)

print("predicted chord:", max(results, key=results.get))

print("chroma shape:", chroma.shape)
print("chroma mean (per pitch class):", chroma_mean)


import matplotlib.pyplot as plt

pitch_classes = ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
plt.bar(pitch_classes, chroma_mean)
plt.title('Chroma Mean for B-low Experiment')
plt.ylabel('Normalized Energy')
plt.show()

