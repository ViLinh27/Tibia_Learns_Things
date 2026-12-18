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
- You have to connect it with your computer via USB cable

---

### how it works

- the tray app reads whatever song you're playing on your windows media controls. It sends the info mentioned above through the USBC cable to the ESP32-C6 board

---

### what it works with

- anything that shows up in windows media popup: spotify, youtube and other sites in browser.
- not formatted for mac

### things needed

- windows 10 or 11 PC
- chrome/edge
  - I used edge
- a 3d printer and aobut 20 g of PLA
  - currently have no access to 3d printer

---

## Use a data cable

### TIP

- find a usbc cable that carries data
- alot of those cables only charge

---

## Buiding the music pal

### 1. Print the case

- 3 pieces
  - base
  - cradle
    - holds the board
  - front frame
- **<u>I haven't printed my pieces yet</u>**

### 2. Put it together ( the board and 3d printed pieces)

### 3. FLash the firmware (one time)

- you only need to do it once
  1. download `now-playing-slab.bin` from Files & downloads section on page
  2. Plug the board into the PC (with cable)
  - NowPlaying.exe can't run yet becauise only one program can talk to the board at a time
  3. in browser, open the espressif web flasher
     4.click on the USBJTAG when everything is plugged in and a pop up shows up. THis makes sure the board
  4. IIf the log says `Chip is ESP32-C6` then the connection is there
  5. change flash address from `0x1000` to `0x0`.
  - this file is full image( booloader and app)
  7. choose `now-playing-slab.bin` file and click `Program`
  - board will retstart by itself
  8. Click `Disconnect`/ close tab
  - browser keeps port open until this is done

#### How to tell firmware is running?

- Screen should say `Start the PC app and keep USB plugged in`

#### Troubleshooting

- COnnect fails or no port shows up
  - try another cable
  - If cable doesn't work
    - hold BOOT
    - tap RESET
    - let go of BOOT
    - click Connect again
- Programming stops partway?
  - Set `Baudrate` to `115200`, then `Connect` and `Program` again

### 4. Install the Windows App

1. Download `NowPlaying-windows.zip`

- Mind the warnings that my show up

2. `Extract All`
3. Move the exe file somwehre it can stay like Documents.

- It'll start from that spot so it's a bad idea to leave it in downloads

4. double click the exe file
5. Windows will maybe show `Windows protected your pc` box since this app is not code-signed

- run it anyway since this is for a dummy project

### 5. Check if it's connected

- click the `^` arrow next to clock to find vinyl record icon. Hover over it to see the song it's sending to slab
- right click icon for its menu
  - start with windows
  - open log
  - quit
- the app finds COM port by itself and reconnects if you unplug the board

### 6. Press play

- BOOT button on board is remote
  - 1 click: play/pause
  - 2 clicks: next track
  - 3 clicks: previous track
  - hold 1 s: rotate screen (portrait/ landscape)
  - hold 2 sec: switch between spinning record and animation

---

## Common troubleshooting

- ### screen stays black after flashing
- ### You see "Start the PC app and keep USB plugged in"
- ### flasher says port is busy/ app can't find board
- ### log says slab has older firmware
- ### accented letters look plain

---

## How did mine go?

- Overall pretty straighforward. Nothing went wrong when putting this together

---

## Extra tinkering options

- slab takes test5 commands over USB

1. `help`
2. `status`
3. `rotate`
4. `speed 4` up to `speed 33`
5. `style disc`, `style anim`, `style cover`

---

## How did my tinkering go?

- I tried it through the Arduino IDE
- The UI for this IDE isn't as straightforward compared to Visual Studio Code (in my opinion) so it took a bit of cursory googling to find where the Serial monitor was

---

## What do I think of this project?

- The main trouble I had was getting used to the Serial monitor and working with an actual board alongside the arduino IDE. I only ever fiddled with it online before
- Overall a good project to help get used to the arduino IDE even if there's no code to work with.
