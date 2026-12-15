# HussHuss Web — Dab Tracker

A phone-browser dab tracker. Open the page, allow the front camera, stand back so your head, shoulders and both arms are in frame — and dab.

- **Fast dab** (one arm snaps diagonally up, the other folds across your face): **HUSS!** Counter, best speed, popup by your hand, spoken HUSS shout.
- **Half dab** (both arms sweep fast to one side): also HUSS.
- **Too slow**: correct pose, not fast enough — snap it!

Pose detection runs **on-device** with MediaPipe Pose Landmarker (Tasks Vision) in the browser. No video is uploaded anywhere. First start needs internet to download the pose model (~6 MB) from Google's CDN.

Browser port inspired by [zoeRam1/husshuss](https://github.com/zoeRam1/husshuss) (Python + MediaPipe desktop app). The dab / half-dab / slow rules are ported faithfully: shoulder-width-normalised geometry, wrist speed in shoulder widths per second, fast dab at 3+/s by default, half-dab sweep at 2+/s. Both thresholds are adjustable with sliders on the page. The spoken "HUSS!" voice clip is embedded in the page, with a Test sound button and mute toggle.

## Install and run from a terminal

The `husshuss` command serves the page on localhost and opens it in your browser. Camera access works on localhost (a secure context). No dependencies beyond Python 3.8+.

### Linux (bash)

```bash
pip install git+https://github.com/k3lick/husshuss-web.git
husshuss
```

Or run without installing:

```bash
git clone https://github.com/k3lick/husshuss-web.git
cd husshuss-web
python3 husshuss.py
```

### macOS

```bash
pip3 install git+https://github.com/k3lick/husshuss-web.git
husshuss
```

Or run without installing:

```bash
git clone https://github.com/k3lick/husshuss-web.git
cd husshuss-web
python3 husshuss.py
```

### Windows (PowerShell)

```powershell
py -m pip install git+https://github.com/k3lick/husshuss-web.git
husshuss
```

Or run without installing:

```powershell
git clone https://github.com/k3lick/husshuss-web.git
cd husshuss-web
py husshuss.py
```

### Termux (Android)

```bash
pkg install python git
git clone https://github.com/k3lick/husshuss-web.git
cd husshuss-web
python husshuss.py --no-open
# then open http://127.0.0.1:8000 in Chrome on the phone
```

Options: `husshuss --port 8123` for another port, `husshuss --no-open` to skip opening a browser, `husshuss --help` for all options. Stop with Ctrl+C.

**Live:** https://k3lick.github.io/husshuss-web/ — open it on your phone in Chrome, tap Start camera, and dab. This is a live, working app, not a demo.

On a phone, camera access needs HTTPS — `getUserMedia` will not run on a plain-HTTP LAN address.

## Notes

- Detection logic was verified offline with synthetic landmark sequences (fast dab counted, slow dab rejected, two-arm sweep counted as half dab).
- Credit: original concept and rules by [zoeRam1/husshuss](https://github.com/zoeRam1/husshuss).
