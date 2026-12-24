# Animating LuNa • The fuse

A production note from THe BRaiD for the LuCiDeMeRGeNCe opening. This is a fictional character study. The shot begins just after the atomic palm and cuts before LuNa coils. The useful question for review is **when do we feel her decision?**

LuNa has accepted that BLeiS is gone. She is still wet-eyed. The target is 1.8 km away, directly along the camera axis. BLeiS’s ember eyes are already hers. The rising temperature makes them blaze. Keep the pupils visible through the brightest frame. The viewer should feel her fury before learning what she is deciding.

## What changed the quality

Our early Blender tests gave us control of a head whose silhouette and expression were still wrong. Adding detail kept those errors. We made a larger gain by choosing one approved drawing, matching it at final viewing size and writing the close-up as editable curves.

Start with the hardest expression. Draw a jaw silhouette, the two eye openings and the mouth cavity. Compare the distances between the inner eye corners, pupils, nose tip and chin against the reference. Check those landmarks before adding lashes, highlights or effects. Hide the surrounding art to see what the face code really supplies.

In this version the face in the two close-ups is drawn by Python as SVG paths, gradients and clipped layers. The hair mass, costume and environment around it come from an illustration with the face removed. The turn, suit change, shoulder lift and wide view use existing illustrated poses, camera moves and coded effects. Those poses have visible steps. This approach gives us a strong frontal performance and leaves continuous head rotation and full-body articulation open for later work.

## Edit map

The cut runs 234 frames at 24 fps, or 9.75 seconds, in a vertical 720 × 1280 frame. Ranges below are inclusive and start at zero.

| Output frames | Source | Direction |
| --- | --- | --- |
| 0–47 | turn.png | Let the first pose breathe. Change drawings at 31, 35 and 40. Cut on closed eyes. |
| 48–105 | Face frames 28–85 | Reopen, look down once, acquire the target at 64–67 and hold. Let the brows catch up. Tighten the crop to keep the collar out of the shot. |
| 106–137 | coat.png | Align the faces in both drawings. Move a narrow luminous edge up the suit. Fade the edge before it crosses the eyes. |
| 138–153 | breath.png | Lift the shoulders in four poses. Let the audience see how much effort the stillness takes. |
| 154–185 | rise.png | Keep both feet planted and the camera level. Lift the hair and disturb the air over the ice. |
| 186–233 | Face frames 84–131 | Re-enter on clenched teeth. Let the jaw release, heat surge and air crackle. Cut before the coil. |

The two close-ups share two source frames across the intervening cuts. To convert an output frame to a face frame, subtract 20 in the first close-up and 102 in the last. Keep those offsets in mind when syncing effects.

## Building the performance

1. **Choose an order for the thought.** Use one deliberate blink. Move the pupils over three frame intervals. Let the inner brows compress, then bring the lids down, then tense the mouth. Play it muted. If the decision only reads with sound, revisit the eyes.
2. **Draw the eyelids around the eyeball.** Two cubic curves share their endpoints. As the eye closes, bring the upper curve to the lower curve. Clip the iris to the opening. Attach the lashes and wet rim to points sampled on those curves. Mirror the horizontal gaze offset on the reflected eye.
3. **Separate the mouth parts.** Keep the upper teeth attached to the upper face. Move the chin and lower teeth together. Clip teeth and tongue to the cavity. Inspect the first few pixels of opening for a stray white line. The current jaw is a front-view approximation.
4. **Protect the human expression.** Warm cheeks, a small wet highlight and a readable dark pupil carried more emotion than fresh tear streams or visible steam. Keep the brow creases quieter in the first pose. Let light come up after focus settles.
5. **Animate the air in layers.** Hold strand roots to the head. Increase displacement toward the tips and offset neighboring strands in time. Check fine strokes against the bright sky as well as dark hair. Use short, irregular arcs late in the shot.
6. **Spend renders on decisions.** Compare the numb pose, closed lids, lock, clench and peak together at phone size. Save approved poses and use fixed random seeds. Adjust one family of controls per review so the cause of a change stays clear.

A small timing function is enough for a first pass. This example uses local face frames.

```python
def ramp(frame, start, end):
    u = max(0.0, min(1.0, (frame - start) / (end - start)))
    return u * u * (3 - 2 * u)

lock = ramp(frame, 44, 47)
brow = ramp(frame, 47, 68)
snarl = ramp(frame, 68, 87)
heat = 0.37 * ramp(frame, 49, 80) + 0.63 * ramp(frame, 87, 121)
```

## Rebuilding from the companion archive

The production files travel separately in `LuNa_Fuse_Source.zip`. This public guide stands alone. The archive includes the five artwork inputs, `performance.py`, `cut.py`, the mixed stereo track `ice.wav`, pinned Python dependencies and `build.sh`. Keep the files together. The mix is supplied as audio, so timing edits that change shot duration also need an audio edit.

The renderer loads Linux Cairo and librsvg shared libraries. We used Python 3.12, NumPy, headless OpenCV, Bash and FFmpeg with libx264 and AAC. A Linux environment under WSL is a possible route on Windows, still untested on the production laptop. No GPU or paid rendering service is required.

From the extracted directory on a Debian-based Linux system with Python 3.12, install the dependencies and run a pose check.

```bash
sudo apt-get install python3-venv libcairo2 librsvg2-2 ffmpeg
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python performance.py 28 47 85 131
```

Inspect the four PNGs in `frames/`. Run `bash build.sh` to fill the cache and export `LuNa_Fuse.mp4`. The build reuses a complete 132-frame cache. After changing the face code or surround, run `python performance.py` explicitly before rebuilding. Changes confined to the edit can reuse the cache. Back up the previous MP4 before exporting to the same directory.

## Review before extending the scene

- Scrub both sides of every cut. Look for collar continuity, moving eye lines, shifting feet, panel borders and light leaking over the pupils.
- Verify 234 decoded video frames and equal 9.75-second streams. Test the actual download on a phone. A successful local decode only verifies the file.
- For a browser proof, include a face-only view and an outline view. Large CSS controls can keep working when scripts are disabled. Include a video fallback for previews that disable interaction.
- The next high-value drawing is an intermediate three-quarter turn. Compare it against the held blink before adding any more effects. Keep the frontal lock as the control shot.

## Animation reading

- [Shawn Kelly on giving a blink a reason](https://www.animationmentor.com/blog/blink-for-a-reason-acting-advice-from-ilm-lead-animator-shawn-kelly/)
- [Animation Mentor on reading gaze through the camera](https://www.animationmentor.com/blog/facial-animation-101/)
- [Animation Tips and Tricks, volume 1, on leading and following in the face](https://content.animationmentor.com/pdfs/TipsAndTricks_Volume1.pdf)
