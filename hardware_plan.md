## 1. What we are building

Build a bench prototype with two wheel-speed sensors, an ESP32, and a VESC-controlled brushless motor. One wheel provides a reference speed. The ESP32 compares both speeds and, during simulated skidding, reduces electric braking on the motor-driven wheel. A button represents the rider’s brake request.

Bike testing and mechanical brake control require further engineering and validation.

## 2. Parts and estimated costs

USD, before tax, delivery, and possible import charges. Manufacturer-listed prices are reference prices. All other ranges are planning allowances awaiting an exact product selection. Check kit contents before buying duplicate parts. Amazon is the preferred shopping source. Links labeled "Amazon search" open shopping searches, with the exact model included where one has been selected. Confirm the model, seller, reviews, Prime eligibility, and delivery date in the listing. Manufacturer prices below are reference prices; Amazon prices may differ. Motor, battery, power protection, and mounting searches are for comparing candidates until the team selects compatible specifications.

### A. Sensor and electronics prototype

| Part | Qty | Estimated line total | Purpose / purchasing note |
| --- | ---: | ---: | --- |
| ELEGOO ESP32 Super Starter Kit | 1 | $36 | Reference price approximately $35.99. Includes the ESP32 and common prototyping components. Confirm the exact package includes breadboards, jumper wires, USB data cable, LEDs, resistors, and buttons. [Manufacturer](https://us.elegoo.com/products/elegoo-esp-32-super-starter-kit) / [Amazon](https://www.amazon.com/dp/B0FR4RGDYN) |
| DFRobot Gravity digital Hall sensor SEN0185 | 2 | $11.80 | Listed at $5.90 each. Operates at 3.3–5 V. Power at 3.3 V for this design. [Amazon search](https://www.amazon.com/s?k=DFRobot+SEN0185+Gravity+Digital+Hall+Sensor) / [Manufacturer](https://www.dfrobot.com/product-1310.html) |
| Small disc magnets | 1 pack | $5–$10 | Start with one securely mounted magnet per demo wheel. [Amazon search](https://www.amazon.com/s?k=small+disc+magnets+6x2mm) |
| Demo wheels, axles, base, sensor brackets, fasteners | 1 set | $10–$20 | Reuse materials where possible. Wheels must rotate independently and magnets must remain attached. [Wheels and axles — Amazon search](https://www.amazon.com/s?k=robot+wheel+axle+kit) / [Base — Amazon search](https://www.amazon.com/s?k=plywood+project+board) / [Brackets and fasteners — Amazon search](https://www.amazon.com/s?k=small+angle+brackets+screws) |
| Digital multimeter | 1 | $15–$30 | Borrow one if available. Check voltage and continuity before connecting electronics. [Amazon search](https://www.amazon.com/s?k=AstroAI+digital+multimeter+DC+voltage+continuity) |
| **Sensor prototype total** | | **$77.80–$97.80** | Includes a multimeter and mounting allowance. |

An optional MPU-6050 breakout adds approximately $13–$20 for acceleration and angular-rate logging. Adafruit lists its breakout at $12.95. It requires estimation software to interpret motion and tilt. [Amazon search](https://www.amazon.com/s?k=Adafruit+MPU6050+3886) / [Adafruit](https://www.adafruit.com/product/3886)

### B. Additions for the powered braking bench

| Part | Qty | Estimated line total | Selection requirement |
| --- | ---: | ---: | --- |
| Single-channel VESC-compatible controller | 1 | $56–$85 | Candidate: Flipsky Mini FSESC4.20, listed at $56 with an $85 reference price. Final selection depends on motor and power source. [Amazon search](https://www.amazon.com/s?k=Flipsky+Mini+FSESC4.20+50A) / [Manufacturer listing](https://flipsky.net/collections/v4-series) |
| Small low-power BLDC motor | 1 | $30–$70 | Choose a documented motor suitable for the controller and test voltage. Direct coupling must allow the wheel to turn the motor during braking. A brushed DC motor requires a different controller. [Amazon search — candidate motors](https://www.amazon.com/s?k=small+sensored+BLDC+motor+VESC) |
| Protected battery pack and matching charger | 1 set | $60–$130 | Select a commercially assembled pack. Confirm voltage at full charge, discharge limits, permitted regenerative charge current, and BMS behavior. Exact pack remains undecided. [Amazon search — battery and charger candidates](https://www.amazon.com/s?k=protected+lithium+battery+pack+matching+charger+BMS) |
| Fuse and holder, suitable disconnect, power leads, connectors, UART harness | 1 set | $25–$50 | Ratings and wire size depend on the selected pack and current limits. The kit's thin jumper wires carry logic signals only. Amazon searches for [DC fuses and holders](https://www.amazon.com/s?k=DC+inline+fuse+holder), [DC disconnects](https://www.amazon.com/s?k=DC+battery+disconnect+switch), [silicone power wire](https://www.amazon.com/s?k=silicone+power+wire), [power connectors](https://www.amazon.com/s?k=AMASS+XT60+connectors), and [VESC UART harnesses](https://www.amazon.com/s?k=VESC+UART+cable). Match ratings, connector size, and pin order before purchase. |
| Secure motor mount, wheel coupling, guard, mounting hardware | 1 set | $25–$60 | Prevent movement and contact with rotating components. Amazon searches for [BLDC motor mounts](https://www.amazon.com/s?k=BLDC+motor+mount+bracket), [shaft couplings](https://www.amazon.com/s?k=flexible+shaft+coupling), and [polycarbonate guard material](https://www.amazon.com/s?k=polycarbonate+sheet). Match the actual motor, shaft diameters, and rig dimensions. |
| **Powered bench additions** | | **$196–$395** | Reuses the sensor prototype electronics. |

**Combined planning estimate:** $273.80–$492.80. With the optional motion sensor, approximately $287–$513. These allowances describe a small bench demonstrator. A complete e-bike conversion, production PCB, weatherproof product, engineering labor, and certification would add costs.

## 3. Proposed wiring map

Assume a classic ESP32-WROOM-32 development board with accessible GPIO pins. Confirm the actual board before wiring. GPIO numbers below are proposed firmware assignments. Connector cavity numbers on the motor controller must come from its exact hardware revision and manufacturer diagram.

### Low-voltage sensor connections

| Device connection | ESP32 connection | Notes |
| --- | --- | --- |
| Both SEN0185 VCC pins | 3V3 | Use the 3.3 V supply. |
| Both SEN0185 GND pins | GND | Shared logic ground. |
| Reference wheel sensor signal | GPIO25 | Count one chosen pulse edge per magnet pass. |
| Motor wheel sensor signal | GPIO26 | Count the same edge convention. |
| Brake request button, first terminal | GPIO27 | Configure input with internal pull-up. |
| Brake request button, second terminal | GND | Pressed means LOW. |
| Optional MPU-6050 SDA | GPIO21 | Confirm breakout pin labels and 3.3 V logic. |
| Optional MPU-6050 SCL | GPIO22 | Match these pins in firmware. |
| Optional MPU-6050 supply / ground | Breakout-documented 3.3 V-compatible supply / GND | Verify the specific breakout's instructions. |
| ESP32 USB | Laptop USB data port | Powers and programs the sensor prototype. |

Check sensor labels rather than relying on wire colors. DFRobot identifies SEN0185 connections as GND, VCC, and signal. Measure outputs before connecting an unfamiliar substitute to the ESP32.

### ESP32 to motor controller — provisional UART interface

| ESP32 connection | Controller connection | Requirement |
| --- | --- | --- |
| GPIO17, configured as TX | UART RX | Confirm controller signal voltage and pinout. |
| GPIO16, configured as RX | UART TX | Confirm controller signal voltage and pinout. |
| GND | UART signal GND | Common reference for this non-isolated interface. |

Use 3.3 V-compatible UART signals. Confirm that the chosen controller exposes these signals and that its firmware supports the selected UART command library. The controller's 5 V power pin is separate from UART logic voltage. Leave it unconnected while powering the ESP32 by USB. Select one documented ESP32 power arrangement before standalone operation.

### Motor power circuit

Battery positive passes through a correctly rated fuse and accessible disconnect to controller battery positive. Battery negative connects to controller battery negative. The three motor phase wires connect to the controller's three phase outputs. Motor sensor wiring, if used, follows the exact motor/controller pinouts.

Keep motor current out of breadboards and Dupont jumpers. A normal bench supply may be unable to absorb regenerative energy. The selected source and protection must handle energy returned during braking, including full-charge conditions. Verify this before enabling regeneration.

## 4. Firmware behavior and team interface

1. Count wheel sensor pulses and record timestamps.
2. Calculate wheel speed from pulse timing, magnet count, and measured circumference. RPM = 60 × pulse frequency / pulses per revolution. Wheel surface speed = circumference × RPM / 60.
3. Detect missing pulses, invalid measurements, and speeds too low for a useful estimate. One magnet per revolution provides slow updates at low speed. Measure this limitation before choosing thresholds or claiming fast ABS response.
4. Read the braking request and start in logging-only mode.
5. Compare motor-wheel speed with reference-wheel speed. Their difference is a bench slip proxy. A freely rolling front wheel on a real bike can also slip, so this alone does not establish true vehicle speed.
6. After bench validation, allow bounded electric braking requests. On excessive simulated slip, reduce requested electric braking. Set maximum command magnitude, maximum change rate, and controller communication timeout explicitly.
7. On invalid speed data, communication loss, or ESP32 reset, enter the defined bench fault state with zero requested motor torque and show a fault. Verify the controller independently times out when commands stop. A real bicycle needs a separately engineered failure strategy and independent rider braking.

Suggested log fields: timestamp_ms, reference_rpm, motor_wheel_rpm, reference_speed_mps, motor_wheel_speed_mps, brake_requested, requested_brake_current_a, controller_fault, sensor_valid, operating_mode.

The simulation teammate should use these same names or agree on a mapping. Start with a deterministic threshold controller for comparison. Any learned controller requires its own model format, runtime, memory/timing checks, bounds, and testing before deployment on the ESP32.

## 5. Market benchmarks

| Existing hardware | Published price reference | What to compare |
| --- | --- | --- |
| Flipsky Mini FSESC4.20 | $56 listed sale / $85 reference | Controller size, interfaces, motor support, configuration, and thermal/current limits. This component would be purchased for our prototype. |
| Flipsky FSESC4.12 | From $70 listed | Alternative controller cost and integration requirements. |
| Bosch eBike ABS | Obtain pricing for an exact equipped bike/system from a dealer | Wheel sensing, brake-pressure regulation, matched brake compatibility, diagnostics, and tested braking behavior. The public product page does not provide a standalone price suitable for our cost comparison. |

Compare equivalent scope. A controller price covers one component. Our prototype total includes tools and a test rig. A future GripSense selling price must cover manufacturing, assembly, packaging, testing, warranty, and business costs. The proposed $49 retail target remains an unvalidated goal.

## 6. Build and verification sequence

- [ ] Inventory parts already owned and confirm the ESP32 model.
- [ ] Read and log each Hall sensor independently.
- [ ] Test both sensors together on hand-spun wheels. Check magnet clearance and missed pulses.
- [ ] Check calculated RPM against a known reference or timed revolution count.
- [ ] Show the braking request and simulated slip event in the serial log and an LED/display.
- [ ] Select exact motor, controller revision, battery, charger, protection, and mounting hardware.
- [ ] Add the exact controller connector diagram and pin numbering to this file.
- [ ] Configure and verify conservative controller current limits and communication timeout.
- [ ] Test low-energy motor rotation on the secured, guarded bench with the team/mentor.
- [ ] Verify power and regeneration behavior before enabling electric braking.
- [ ] Test sensor disconnection, controller disconnection, and ESP32 reset behavior.
- [ ] Record measured results, actual spending, remaining limitations, and video evidence.

## Sources

- ESP32 starter kit and product contents: https://us.elegoo.com/products/elegoo-esp-32-super-starter-kit
- Hall sensor price: https://www.dfrobot.com/product-1310.html
- Hall sensor supply and pinout: https://wiki.dfrobot.com/sen0185/
- Flipsky controller prices: https://flipsky.net/collections/v4-series
- Flipsky voltage guidance: https://flipsky.net/blogs/vesc-tool/what-are-the-differences-between-mini-fsesc4-20-and-mini-fsesc6-7
- ESP32 UART configuration: https://docs.espressif.com/projects/arduino-esp32/en/latest/api/serial.html
- Optional motion sensor: https://www.adafruit.com/product/3886
- Bosch eBike ABS functions and brake compatibility: https://www.bosch-ebike.com/en/products/abs

Manufacturer specifications and prices can change. Recheck the exact selected listings before purchase and wiring.
