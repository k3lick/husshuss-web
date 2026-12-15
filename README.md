# HussHuss Web — Dab Tracker

A phone-browser dab tracker. Open the page, allow the front camera, stand back so your head, shoulders and both arms are in frame — and dab.

- **Fast dab** (one arm snaps diagonally up, the other folds across your face): **HUSS!** Counter, best speed, popup by your hand, synthesized shout.
- **Half dab** (both arms sweep fast to one side): also HUSS.
- **Too slow**: correct pose, not fast enough — snap it!

Pose detection runs **on-device** with MediaPipe Pose Landmarker (Tasks Vision) in the browser. No video is uploaded anywhere. First start needs internet to download the pose model (~6 MB) from Google's CDN.

Browser port inspired by [zoeRam1/husshuss](https://github.com/zoeRam1/husshuss) (Python + MediaPipe desktop app). The dab / half-dab / slow rules are ported faithfully: shoulder-width-normalised geometry, wrist speed in shoulder widths per second, fast dab at 3+/s by default, half-dab sweep at 2+/s. Both thresholds are adjustable with sliders on the page. Sound is a synthesized WebAudio shout (no audio files), with a Test sound button and mute toggle.

## Run it

It's one static `index.html`. Camera access needs a secure context (HTTPS or localhost).

### Linux (bash)

```bash
git clone https://github.com/k3lick/husshuss-web.git
cd husshuss-web
python3 -m http.server 8000
# open http://localhost:8000
```

### macOS

```bash
git clone https://github.com/k3lick/husshuss-web.git
cd husshuss-web
python3 -m http.server 8000
# open http://localhost:8000
```

### Windows (PowerShell)

```powershell
git clone https://github.com/k3lick/husshuss-web.git
cd husshuss-web
python -m http.server 8000
# open http://localhost:8000
```

**Live:** https://k3lick.github.io/husshuss-web/ — open it on your phone in Chrome, tap Start camera, and dab. This is a live, working app, not a demo.

On a phone, camera access needs HTTPS — `getUserMedia` will not run on a plain-HTTP LAN address.

## Notes

- Detection logic was verified offline with synthetic landmark sequences (fast dab counted, slow dab rejected, two-arm sweep counted as half dab).
- Credit: original concept and rules by [zoeRam1/husshuss](https://github.com/zoeRam1/husshuss).
