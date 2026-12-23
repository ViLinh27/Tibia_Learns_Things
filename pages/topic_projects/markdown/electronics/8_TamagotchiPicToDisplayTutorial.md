# How to build your first tamagotchi by Cova

- From this [link here](https://hyphenbycova.com/tutorials/how-to-build-your-first-tamagotchi?mcp_token=eyJwaWQiOjM2Mjg0MzIsInNpZCI6NjQ4OTA2NjczLCJheCI6ImI4YTYzODI0NzA0OGMxODhjZWFkNzc4NmNjZjM5MTA4IiwidHMiOjE3OTcxMjgyNTQsImV4cCI6MTc5OTU0NzQ1NH0.DXf4KfCbpy1GengaeVZKF8GXQ4VjeMx3bSL6WwEcgEo)

- It's really just a tutorial on <u>how to display an image onto an LCD screen</u>
  - Useful for beginners
- I will be using the [benchtwin circuit](https://benchtwin.com/) simulator because you can specify the model of each part

## What you need

- The brain
  - ardunio UNO R4 Minima
- The face
  - a waveshare 2-inch LCD module
- The connections
  - 8 female-to-male jumper wires

## The Build

### 1. Connect the screen

| On the LCD | On the arduino | what it does                             |
| ---------- | -------------- | ---------------------------------------- |
| VCC        | 5V             | Power for this Waveshare module          |
| GND        | GND            | shared ground                            |
| DIN        | D11            | sends pixel data to screen               |
| CLK        | D13            | keeps data in time                       |
| CS         | D10            | selects the display                      |
| DC         | D7             | switches between commands and pixel data |
| RST        | D8             | resets the display                       |
| BL         | D9             | turns on the backlight                   |

- bench twin has a window on the right that lets you conveniently pick which pin on which part to attach wires to, with a button click (add wire)

### 2. Draw your little friend

- I'm going to draw my assets in the Pixilart app

### 3. Put your art on the screen

- Plug the wired arduino into yor computer with the usb-c data cable
  - since I'm using benchtwin, I don't need to do that.
    - I just need to open up the IDE in the simulator
- There's instructions on how to upload the board into the right ide manually:
  - 1.Download Arduino IDE.
  - 2. Open Arduino IDE. In Boards Manager, install Arduino UNO R4 Boards. Select Arduino UNO R4 Minima and the USB port where it appeared.
  - 3. In Library Manager, install Adafruit ST7735 and ST7789 Library and its dependencies.
    - In Benchtwin, there's a libraries tab in the included IDE where you search for the libraries mentioned above
  - 4. Open the sketch. If your image data came in a separate .h file, put it in the same folder as the .ino. The sketch sends the PNG’s colors to the display as a 16-bit RGB565 bitmap.
  - 5. Click Verify, then Upload. When the board restarts, look down at the screen. There’s your drawing!

- I'm using my own art (so a still png). The tutorial says to use ChatGPT to convert your png to an RGB565 array but I'm using [this website](https://image2cpp.com/) recommended to me.
  - save the C array as `my_pet.h`
    - I named mine `lcddog.h`
  - Put that header in the same folder as your `.ino` sketch

## First simulation: Failure

- The image shows up full of static on the screen
- The main difference I"m seeing so far is that the libraries (.h files ) are in a different order and the loop() in the online ide has default code

```
static unsigned long lastRead = 0;
if(millis() - lastRead >= 500) {
    lastRead = millis();
}
delay(10);
```

## Second simulation: Failure

- I only put the default code back into loop()
- The libraries are still in a different order compared to the tutorial
  - I'll try switching those around

### Third simulation: Technical failure?

- What I did:
  - THe dimensions of my image were 128 by 128 so I tried changing the dimensions of the screen in the code
  - I also switched around the libraries order
- Result:
  - for some reason the dog shows up with inverted colours
    - including transparent area (background) in PNG

### Fourth Simulation: success

- I looked up the inverted colour problem online and got results that mentioned the panel's hardware inversion mode had a problem (Fixing full screen negative colours( black<->white, red<->cyan))
  - I tried toggling the `invertDisplay()` from `true` to `false`.
    - That worked

### Read the full Project report <a href="/tamagotchi-img-display" target="_self">here</a>
