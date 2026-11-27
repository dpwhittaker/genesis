# Retouching album item 0818 (page 6)

A visitor's arm and phone covered the left edge of the Abu Simbel relief of
Ramesses offering wine to the deified Ramesses. Only that corner is replaced:

1. **Input.** Album item 0818, EXIF-rotated, cropped to x 0–0.95, y 0.08–0.76
   of the original, scaled to 2000 px wide and saved with no metadata.
2. **Gemini.** `gemini_edit.py KEYFILE gemini-3-pro-image in.jpg out 5:4 "<prompt>"`
   (Nano Banana Pro, 2K). The prompt asked it to remove the arm, hand and phone,
   restore the throne back and hieroglyph column behind them, and change
   nothing else. The key is read from a file and never printed or committed.
3. **Align.** `align.py original gemini fit.npy` fits a scale and shift on the
   wall outside the arm strip (scale 1.163, shift −10 px). `composite.py` refines
   it with OpenCV ECC (correlation 0.91).
4. **Blend.** `composite.py original gemini fit.npy composite.png mask.jpg`
   finds the arm where the two images differ in the lower-left strip, grows
   and feathers that mask, colour-matches Gemini's pixels to the photograph in
   a ring around it, and blends them in only there (6% of the frame).
5. **Crop.** Composite box (205, 47, 1958, 1502), exported at 1400 px:
   `sessions/bonus-temples-of-egypt/photos/abu-simbel-self-offering.jpg`.

The source sheet and the handout's caption say the corner is a reconstruction.
