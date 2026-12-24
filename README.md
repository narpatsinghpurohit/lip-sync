# 🗣️ Blender Lip Sync Addon

> **This is a modified fork, not the official add-on.** The original is [Charley3d/lip-sync](https://github.com/Charley3d/lip-sync) by Charley 3D, who wrote Lip Sync and deserves the credit for it. It is based on version 2.3.2 and keeps the same licence, GPL-3.0-or-later.
>
> **Changed on 25 December 2026, version 2.3.3-blender5, to run in Blender 5:**
> - Added the Python 3.13 builds of cffi, charset_normalizer, regex and rpds_py, in the same versions as before. The Python 3.11 builds are still included.
> - Sprite sheet and pose animation read curves from action slots, because Blender 5 removed `Action.fcurves`.
> - Settings are read and written as properties, because `props["name"]` no longer reaches them in Blender 5. This also fixes the language download that stayed on "Downloading...".
> - The add-on still starts when the language list cannot be reached.
> - Added the English sounds in "go", "under" and "first", which were treated as unknown.
>
> Tested in Blender 5.3.1 on macOS (Apple silicon) only. Build it with `blender --command extension build --split-platforms`.

Official Documentation: [https://docs.cgpoly.io](https://docs.cgpoly.io/lip-sync-documentation)

A **Blender addon** for automatic lip-syncing based on audio input.  
Cross-platform (Windows, macOS, Linux), works **out of the box** with **~25 languages**.

⚡ **Just install it from Blender’s Add-ons panel and you’re ready to go!**
## Video Demo

https://github.com/user-attachments/assets/cb90ea7b-02fc-4ca1-b19f-631024cd79cd

https://github.com/user-attachments/assets/57ea3912-2d50-4090-ba49-3035ab673a05

Animated Platformer Character by [Quaternius](https://poly.pizza/m/kKtL4zvS3n)

Wall Art 06 by Jarlan Perez [CC-BY](https://creativecommons.org/licenses/by/3.0/) via [Poly Pizza](https://poly.pizza/m/1U5roiXQZAM)

---

## ✨ Features

- 🎤 Converts voice audio into animated mouth shapes
- Interpolates between Shape Key to give natural lips motion
- 🖼️ Projects a viseme **spritesheet** onto your character’s face (one spritesheet is shipped with the add-on, but you can use your own)
- 🧠 Uses offline speech recognition (Vosk + Phonemizer + eSpeak)
- 🖥️ Fully supported on Windows, macOS and Linux
- 🔜 Future upgrade: **Pose-based animation** for facial rigs

## 📦 Installation

1. Open Blender.
2. Go to **Edit > Preferences > Get Extensions**.
3. Look for **Lip Sync**
4. Install it – done!

When you select a Language Model for the first time, Model file is downloaded and cached for future uses  (~40Mo, depending on the language).

## 🛠️ How to Use (Spritesheet)

1. Import or create a 3D character.
2. Add your movie / sound clip in Video Sequencer
3. Go to the **Lip Sync** tab in the **N-panel**.
4. Select your Language among 30 available languages.
5. Click **Add Spritesheet on Selection** 
6. Click **Set Mouth Area** from **Edit Mode**
7. Click **Analyze Audio** and wait few seconds – your character now speaks!

## 🚧 Roadmap

- [x] Sprite-based viseme projection
- [x] Timeline keyframe baking
- [x] Shapekey-based viseme support
- [ ] Pose-based animation

## 🐞 Known Issues

- Characters require no rotation and applied Scale

## 🧩 Compatibility

- Blender **4.4+**
- Works on **Windows**, **macOS**, and **Linux**

## 🤝 Contribute

Found a bug or want to help improve the addon?  
Open an issue or submit a pull request – contributions are welcome!

## 📜 License

This project is licensed under the [GNU General Public License v3.0 or later](https://spdx.org/licenses/GPL-3.0-or-later.html).

---

Made with ❤️ by [Charley 3D](https://github.com/charley3d)
