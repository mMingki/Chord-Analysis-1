Chord Analysis project



1\. Baseline

   - File: audio/cmaj7\_piano.wav

   - Predicted: C(0.8101), Cmaj7(0.9759),

   - Graph: figures/cmaj7\_baseline.png



2\. B-low

   - File: audio/cmaj7\_piano\_B\_velocity\_down.wav

   - Predicted: C(0.9477), Cmaj7(0.9325)

   - Graph: figures/cmaj7\_B\_down.png



3. G-low

   - File: audio/cmaj7\_piano\_G\_velocity\_down.wav

   - Predicted: C(0.7456), Cmaj7(0.9328)

   - Graph: figures/cmaj7\_piano\_G\_velocity\_down.png



4. E-low

   - File: audio/cmaj7\_piano\_E\_velocity\_down.wav

   - Predicted: C(0.7236), Cmaj7(0.9273)

   - Graph: figures/cmaj7\_piano\_E\_velocity\_down.png



5. C-low

   - File: audio/cmaj7\_piano\_C\_velocity\_down.wav

   - Predicted: C(0.6443), Cmaj7(0.8951)

   - Graph: figures/cmaj7\_piano\_C\_velocity\_down.png



<Results \& Significance>



-This experiment shows how a chord recognition algorithm responds to changes in individual note velocities within a Cmaj7 chord.



-When the B note is lowered, the predicted probability of Cmaj7 decreases slightly, while lowering C, E, or G shows a more noticeable decrease.



-The relative chroma values still reflect the intended pattern, indicating that the algorithm is sensitive to individual note energies.



<Limitations / Observations>



-Although the initial velocity for all notes was set to 80, actual measurements show slight deviations among notes, and the reason is unclear.



-At first, only the B note was lowered, but later C, E, and G were also lowered to 30 for more complete results. This caused some mixing of content between files, and the graphs vary a bit more, though the overall pattern is the same.



-Future experiments should have a clearly defined plan for velocity adjustments before starting, to ensure consistent and interpretable results.

