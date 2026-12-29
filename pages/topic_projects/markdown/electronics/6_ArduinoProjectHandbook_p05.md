# Arduino Project Handbook

25 Practical Projects to get you started by Mark Geddes

## **Part 1: LEDS**

## <u>Project 5: Plant Monitor</u>

- Page 45 of the book

### **GOAL** : Learn new type of **analog sensor** that <u>detects moisture levels</u>. Set up light and sound alarm system to tell you when your plant needs watering.

### Supplies

- arduino board
- jumper wires
- LED
- HL-69 hygrometer soil moisture sensor
- Piezo buzzer

### How it Works

- THe prongs of the moisture sensor detects mositure level in surrounding soil by passing current through soil and measure resistance
- Damp soil conducts electrictity easily
  - less resistance
- Dry soil conducts poorly
  - higher resistance
- The parts of the sensor (figure 5-1)
  - actual prog sensor(a)
    - 2 pins on sensor need to connect to 2 separate pins on controller
      - connecting wires usually supplied
  - controller (b)
    - other side of controller has 4 pins
    - 3 of which connect to arduino
    - 4 pins from left to right
      - AO (analog out)
      - Do (digital out)
      - VCC (figure 5-2)
      - we can read values from controller through IDE when it's connected to computer

- Reference photo 5-1
  - ![reference photo]()
- Reference photo 5-2
  - ![reference photo]()

- lower readings: more moisture detected
- higher readings: dry
  - reading > 900
    - is your plant still alive
  - LED will light and buzzer will sound

### The Build

- | Sensor Controller | Arduino  |
  | ----------------- | -------- |
  | VCC               | +5V      |
  | GND               | GND      |
  | AO                | A0       |
  | DO                | Not used |

- | LED          | Arduino |
  | ------------ | ------- |
  | Positive leg | Pin 13  |
  | Negative leg | GND     |

- Reference photo 5-3
  - ![reference photo]()

- Reference photo 5-4
  - ![reference photo]()

- - Reference photo 5-5
  - ![reference photo]()

- My hardware setup before looking at the reference photo
  - ![my hardware setup 01]()

- My hardware setup after looking at the reference photo
  - ![my hardware setup 01-1]()
- - Reference photo 5-6
  - ![reference photo]()
- The hardware in tinkercad is kind of different.
  - The sensor isn't the 2 part one like in the book (the one with a separate sensor and controller).
  - It looks like during the simulation I can manually set the sensor to wet or dry to mess with what is going into the rest of the parts.
  - I don't expect this first simulation to work because of the differing parts
  - Not sure if the sensor in tinkercad has a potentiometer I can calibrate the plant monitor with.
- The hardware in benchtwin matches the project list better because you can search the HL-69 moisture sensors
- Reference photo 5-6 with the potentiometer on controller thing
  - ![reference photo]()

### The Sketch

- what does it do
  - defines arduino pin A0 so it reads nmoisture sensor value
  - defines arduino pin 11 as output for buzzer
  - define pin 13 as output for LED
  - Serial.Println() function sends reading from sensor to IDE
    - we see value on screen this way
  - change vlaue in this line `if(analogRead(O) > 900){` depending on reading from sensor when dry
- My code (copied from book)
  - ![my code 01]()
- The sensor was not calibrated yet
  - I'm not sure where the serial monitor on the IDE inside benchtwin would be

### Simulation 01

- Tinkerkad doesn't have the necessary parts for this project (exact models), so I had to switch to Benchtwin.com (where you can search parts by model)

### Simulation 02

- The light turns on when the soil has low wetness, but the buzzer is always on during simlation no matter soil wetness.
- almost there but something is probably wrong in the code
  - couldn't hurt to double check if the buzzer is connected to the other parts correctly though
- Looks like I did not connect the wires from the buzzer to the controller correctly. I had the black wire go from the ( - ) on the buzzer to the soil moisture sensor instead of the GND on the arduino controller.

### Simulation 03

- Pin 11 is overloaded
  - It's supplying 200 mA
  - microcontroller pins are made for 20 mA (40 max)

### SImulation 04

- I retried the simulation with all the code about the buzzer commented out to see why there was still a consistent buzzer noise.
- think I'm missing something about the Benchtwin UI so I'm going to try to recrate the project

### SImulation 05

- Benchtwin simulation
- I tried recreating the project from scratch and making sure the code was more accurate tot he book. The light goes off just fine, but the buzzer still needs work.

- I have learned that I can work with lights just fine when it comes to analog outputs. I still need work with sound output

- I am going to go to the next project anyway.
