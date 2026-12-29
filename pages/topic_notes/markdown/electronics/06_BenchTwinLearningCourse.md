# Learn BenchTwin course

- free course from first LED to robot in field
- skill level: beginner
- time to complete: about 3.5 hours
- 42 modules

---

# Unit 1 Getting Around

- bench
  - each gridline is 2.54 mm apart (1 inch or so)
    - the spacing of pin headers and breadboard holes
  - helps guess distance and size at a glance
- check yourself:
  - check 2 parts line exactly, which view is best
    - from top
- can search for alot of parts to add to bench
-

---

# Unit 2 Wire

## your first circuit

- LED needs current flowing from + to - through resistor so it does not burn out
- wire this to the ESP43 3.3 V supply
- click a pin, then pin you want to connect to

### circuit is a loop

- flow goes from l+ to GND (-), if loop broken anywhere, the circuit has nowhere to go
- LED
  - - anode (long leg)
  - - kathode (short leg)
- current flows A to K
- resistor
  - without it, current shoots up and LED burns out
  - sets the current
    - I = (V- V^(LED)) / R
    - HEre it's (3.3V - 2V) / 220 Ohms = 6 mA
