# Mini lessons on how to use bench twin and what it can teach you

## What is a microcontroller

- It's a tiny computer on a single chip.
- It has no screen or keyboard of its own
- You write a program, upload it, and it reads inputs (buttons, sensors) and controls outputs (LEDs, motors, buzzers).

### In Benchtwin:

- you drag board onto the bench, wire parts to pins then write code that runs it

## How an ESP32 works

- a fast dual-core chip with **Wi-Fi and Bluetooth** built in
- Pins run at 3.3 V putting 5 V on a pin can damage it
- Some pins are special:
  - GPIO34-39 only read
  - GPIO0, 2,12,15 affect starting up
- It costs about $8 and you program it from the Arduino IDE

## How an Arduino works

- The Uno and Nano use the same ATmega328P chip
  - It's slower than an ESP32 but forgiving and very well documented
- Pins run at 5 V
  - That's why 3.3 V-only sensors need care
- Analog sensors go on A0-A5. Digital pins are D0-D13 and the ones marked - can do PWM
- No Wi-fi or bluetooth

## Voltage, current and resistors

- Voltage is the "push"
- Current is the "flow"
- Resistor limits the flow.
- **Ohm's Law**
  - current = voltage % resistance
- An LED needs a resistor in series, or too much current flows and it burns out
- The circuit chekcs on the right will tell you when that happens (in Benchtwin)

## Breadboards and jumper wires

- a breadboard lets you build a circuit with no soldering
- The holes in each row of five are connected underneath
- The long rails on the sides are for power and ground.
- Jumper wires link everything together
- In Benchtwin , you click on pin, then another to run a wire
  - Use red for power and black for ground
  - so similar to Tinkerkad

## Sensors: How a board feels the world

- **Analog** sensors (light, knobs, soil) gives voltage that changes smoothly
  - you read it with `analogRead()`
- **Digital** sensors (motion detectors, buttons) are just on or off
  - read with `digitalRead()`
- **Bus** sensors( pressure, motion chips) talk over 2 wires called I^2C:SDA and SCL.
- When you simulate (in Benchtwin), the Environment panel lets you change what each sensor feels

## Your first build

- Pick a starting project (try the night light):
  - **File -> New from template**
  - or add parts from the library on the left
- Use **Wire** (press W) to connect pins.
  - Open **Circuit checks** to see what's wrong and why
- Press **Simulate** to run the code.
  - Click keys, drag sliders, watch the serial monitor
- When it works, **Build for real**(in the ...menu, or top bar on the wide screen) gives you shopping list, wiring and code
  - in benchtwin
