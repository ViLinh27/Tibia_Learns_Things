# Benchtwin Lessons

---

## Your First Circuit

### The HELLO WORLD of Electronics: Making an LED blink with code

- Made with ESP32
- I have done this with arduino in tinkerkad but always good to review basics
- Supplies
  - ESP32 DEVkit v1
  - LED 5mm
  - resistor
    - limits current coming into LED
    - starts at 220 Ohms
  - wires
- Steps
- connect D2 to a resistors leg
- connect the other resisitor leg to the posititve leg on the LED
- the negative ledg with go to GND on the controller
- Check the circuit
  - the LED gets about 5.9 mA. (safe for LED and for pin)

- Code

```
// Blink the LED built into your board (LED_BUILTIN is pin 2 on an ESP32).
const int LED = LED_BUILTIN;

void setup() {
  Serial.begin(115200);
  pinMode(LED, OUTPUT);
}

void loop() {
  digitalWrite(LED, HIGH);
  Serial.println("LED on");
  delay(100);
  digitalWrite(LED, LOW);
  Serial.println("LED off");
  delay(100);
}

```

---

## Your first 3d part

### goal

- build small plate with hole in it
- the kind youd 3d print to mount sensor and donwload it for a 3d printer

### steps

- make a plate out of the 3d modeling tools
- make a hole in the plate
