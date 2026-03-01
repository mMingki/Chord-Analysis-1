import librosa
import numpy as np

y, sr = librosa.load("audio/cmaj7_piano.wav", sr=None)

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