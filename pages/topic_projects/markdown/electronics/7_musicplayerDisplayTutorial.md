# Music Play Pal

- [Tutorial from this site here](https://printpal.io/projects/music-play-pal)

---

## What is this thing?

- A tiny desk screen that shows what's playing on your PC:
  - song
  - artist
  - album cover, spinning like a vinyl record
- press button to pause or skip
- one USB-C cable
- no wifi
- no coding

---

## Things you'll need

### electronics

- waveshare ESP32-C6-LCD-1.47
  - includes screen and a button and usbc port
- usb-c data cable

### printed (STL files to print)

- printed case (3 pieces)

### consumable (need for printing)

- PLA filament

### tools and software

- NowPlaying.exe
  - free windows tray app
  - in files and downloads
- Chrome or edge
  - to flash the board once from browser (needs web serial)

---

## files and downloads needed

| File name              | File type |
| ---------------------- | --------- |
| body stand.stl         | STL       |
| Stand Project.step     | STEP      |
| Stand_project.f3d      | F3D       |
| now-playing-slab.bin   | BIN       |
| NowPlaying-windows.zip | ZIP       |

---

## What you're building

- Music player that shows what's playing on your computer, and has a button to pause and play

---

### how it works

- the tray app reads whatever song you're playing on your windows media controls. I tsends the info mentioned above through the USBC cable to the ESP32-C6 board

---

### what it works with

- ## anything that shows up in windows media popup: spotify, youtube and other sites in browser.

### things needed

- windows 10 or 11 PC
- chrome/edge
- a 3d printer and aobut 20 g of PLA

---

## Use a data cable

### TIP

- find a usbc cable that carries data
- alot of those cables only charge

---

## Buiding the music pal

1. Print the case

- 3 pieces
  - base
  - cradle
    - holds the board
  - front frame
- **<u>I haven't printed my pieces yet</u>**

2. Put it together ( the board and 3d printed pieces)
3. FLash the firmware (one time)

- you only need to do it once
  1. download `now-playing-slab.bin` from Files & downloads section on page
  2. Plug the board into the PC (with cable)
  - NowPlaying.exe can't run yet becauise only one program can talk to the board at a time
  3. in browser, open the espressif web flasher
  4.
