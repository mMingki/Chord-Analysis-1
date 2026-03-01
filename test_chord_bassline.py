import librosa
import matplotlib.pyplot as plt
import os


baseline_wav = "audio/cmaj7_piano.wav"


y, sr = librosa.load(baseline_wav, sr=None)


chroma = librosa.feature.chroma_stft(y=y, sr=sr)
chroma_mean = chroma.mean(axis=1)


pitch_classes = ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
plt.bar(pitch_classes, chroma_mean)
plt.title('Baseline Chroma Mean')
plt.ylabel('Normalized Energy')
plt.savefig("figures/cmaj7_baseline.png")
plt.close()