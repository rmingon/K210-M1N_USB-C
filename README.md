<h1 align="center">K210 M1n USB-C Carrier</h1>

<p align="center">
  A compact carrier board for the <b>Sipeed M1n</b> (Kendryte K210) M.2 module:<br>
  USB-C power, CH340C USB-to-UART with one-click flashing, and a 40-pin GPIO breakout.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/KiCad-10-314CB0?logo=kicad&logoColor=white" alt="KiCad 10">
  <img src="https://img.shields.io/badge/PCB-2%20layers%20%C2%B7%2034%20%C3%97%2056%20mm-2E7D32" alt="2 layers, 34 x 56 mm">
  <img src="https://img.shields.io/badge/MCU-Kendryte%20K210-C62828" alt="Kendryte K210">
  <img src="https://img.shields.io/badge/firmware-MaixPy-F9A825" alt="MaixPy">
</p>

<p align="center">
  <img src="docs/images/cover.jpg" alt="Assembled board with a Sipeed M1n module and camera, powered over USB-C" width="520">
</p>

---

## Highlights

- **M.2 Key-B socket** (Amphenol MDT320B03001) for the Sipeed M1n module.
- **USB-C** device port (USB 2.0) with 5.1 kΩ CC pull-downs, works with any USB-C or USB-A to C cable.
- **CH340C** USB-to-UART bridge, crystal-less, wired to the K210 UARTHS (`IO4` / `IO5`).
- **Automatic reset and boot**: DTR and RTS drive `BOOT` and `RST`, so kflash and MaixPy IDE flash the board without touching a button.
- **On-board 3.3 V LDO** (AMS1117-3.3) for the USB bridge.
- **40-pin breakout** (2 × 20, 2.54 mm) exposing 40 K210 GPIOs.
- **Two LEDs**: power indicator and a user LED on `IO18`.
- Tested end to end: UART console, auto-reset, ROM ISP entry and GPIO control.

## Board views

<table>
  <tr>
    <td colspan="2" align="center"><img src="docs/images/render-3d.png" alt="3D render" width="100%"><br><sub>3D render</sub></td>
  </tr>
  <tr>
    <td align="center" width="50%"><img src="docs/images/render-top.png" alt="Top side" width="100%"><br><sub>Top</sub></td>
    <td align="center" width="50%"><img src="docs/images/render-bottom.png" alt="Bottom side" width="100%"><br><sub>Bottom</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/images/layout-top.svg" alt="Top copper layout" width="100%"><br><sub>Top copper and silkscreen</sub></td>
    <td align="center"><img src="docs/images/layout-bottom.svg" alt="Bottom copper layout" width="100%"><br><sub>Bottom copper (mirrored)</sub></td>
  </tr>
</table>

<details>
<summary><b>Schematic</b></summary>
<br>
<img src="docs/images/schematic.svg" alt="Schematic" width="100%">
</details>

## Hardware

### Power

| Rail | Source | Feeds |
|---|---|---|
| `+5V` | USB-C VBUS | M1n module (M.2 pins 2 and 4), AMS1117 input, power LED |
| `+3V3` | AMS1117-3.3 (U3) | CH340C, `BOOT` pull-up |
| `+1V8` | M1n module (M.2 pin 75) | `RST` pull-up |

The M1n generates its own core and I/O rails from 5 V. The on-board LDO only supplies the USB bridge, so the bridge always talks to the K210 at 3.3 V logic levels.

### USB-UART and auto-programming

The CH340C runs from 3.3 V (`V3` tied to `VCC`). Its modem lines drive the K210 boot straps:

| CH340C | Path | K210 | Effect when asserted (low) |
|---|---|---|---|
| `TXD` | direct | `IO4` (UARTHS RX) | |
| `RXD` | direct | `IO5` (UARTHS TX) | |
| `RTS#` | D3 BAT20J Schottky | `RST` (M.2 pin 10) | Pulls reset low |
| `DTR#` | R7 1.1 kΩ | `BOOT` (M.2 pin 53) | Selects ROM ISP mode at reset |

R1 (10 kΩ to `+1V8`) and R2 (10 kΩ to `+3V3`) keep `RST` and `BOOT` high when the port is closed. This is the standard Sipeed auto-reset scheme, compatible with kflash, kflash_gui and MaixPy IDE.

### LEDs

| Ref | Colour | Driven by | Resistor |
|---|---|---|---|
| D2 | Red | `+5V` (power) | R3 500 Ω |
| D1 | Red | `IO18` (user, active high) | R4 1.1 kΩ |

### GPIO header (J1)

Pin 1 is marked with a square pad. All 40 pins are K210 GPIOs; there is no power or ground on this header.

| Pin | Signal | Pin | Signal |
|---:|---|---:|---|
| 1 | IO47 | 2 | IO39 |
| 3 | IO45 | 4 | IO37 |
| 5 | IO43 | 6 | IO38 |
| 7 | IO41 | 8 | IO36 |
| 9 | IO40 | 10 | IO34 |
| 11 | IO42 | 12 | IO35 |
| 13 | IO44 | 14 | IO32 |
| 15 | IO46 | 16 | IO33 |
| 17 | IO8 | 18 | IO30 |
| 19 | IO6 | 20 | IO31 |
| 21 | IO5 (UARTHS TX) | 22 | IO28 |
| 23 | IO4 (UARTHS RX) | 24 | IO29 |
| 25 | IO9 | 26 | IO26 |
| 27 | IO11 | 28 | IO27 |
| 29 | IO10 | 30 | IO24 |
| 31 | IO13 | 32 | IO25 |
| 33 | IO12 | 34 | IO22 |
| 35 | IO15 | 36 | IO23 |
| 37 | IO14 | 38 | IO20 |
| 39 | IO17 | 40 | IO21 |

`IO4` and `IO5` are shared with the CH340C. Leave them free if you use the USB console.

### Camera

The camera (OV2640, or OV3660 with MaixPy v0.6.2 or later) plugs straight into the FPC connector on the M1n module. It does not go through this carrier board.

## Getting started

1. Insert the M1n module in the M.2 socket.
2. Plug the board into a computer with a USB-C cable. The red power LED turns on.
3. The CH340C enumerates as `1a86:7523`:
   - macOS: `/dev/cu.usbserial-*` (driver built into recent macOS versions)
   - Linux: `/dev/ttyUSB*`
   - Windows: `COMx` (install the WCH CH340 driver if needed)
4. Open the console at **115200 baud**. With MaixPy installed you get the `>>>` REPL.

### Flash firmware

```bash
pip install kflash
kflash -p /dev/cu.usbserial-10 -b 1500000 maixpy.bin
```

No button press is needed: kflash toggles DTR and RTS to enter ISP mode, flashes, then resets the board.

### Example: blink the user LED

[`firmware/main.py`](firmware/main.py) blinks D1 at 5 Hz. Copy it to `/flash/main.py` (with MaixPy IDE or any MicroPython file transfer tool) and reset the board:

```python
from fpioa_manager import fm
from Maix import GPIO
import time

fm.register(18, fm.fpioa.GPIOHS0, force=True)
led = GPIO(GPIO.GPIOHS0, GPIO.OUT)
while True:
    led.value(1); time.sleep_ms(100)
    led.value(0); time.sleep_ms(100)
```

## Bill of materials

| Ref | Value | Package | LCSC |
|---|---|---|---|
| C2, C4, C9 | 100 nF 50 V X7R | 0603 | [C30926](https://jlcpcb.com/partdetail/C30926) |
| C3 | 10 µF 10 V X5R | 0603 | [C19702](https://jlcpcb.com/partdetail/C19702) |
| C20 | 10 nF 50 V X7R | 0603 | [C57112](https://jlcpcb.com/partdetail/C57112) |
| D1, D2 | LED, red | 0603 | |
| D3 | BAT20J | SOD-323 | [C155590](https://jlcpcb.com/partdetail/C155590) |
| R1, R2 | 10 kΩ | 0603 | |
| R3 | 500 Ω | 0603 | |
| R4, R7 | 1.1 kΩ | 0603 | |
| R5, R6 | 5.1 kΩ | 0603 | |
| U3 | AMS1117-3.3 | SOT-223 | [C6186](https://jlcpcb.com/partdetail/C6186) |
| U4 | CH340C | SOIC-16 | |
| J1 | 2 × 20 header, 2.54 mm, right angle | THT | |
| J2 | Amphenol MDT320B03001, M.2 Key-B | SMD | |
| J3 | USB-C receptacle, USB 2.0, 16 pins (GCT USB4105) | SMD | |

## Repository layout

```
.
├── hardware.kicad_pro   KiCad project
├── hardware.kicad_sch   Schematic
├── hardware.kicad_pcb   PCB layout (2 layers, 34 × 56 mm, 1.6 mm)
├── firmware/            MaixPy test scripts
└── docs/images/         Photo, renders and exports used in this README
```

## Manufacturing

Gerbers, drill files, BOM and placement files are generated with the KiCad **Fabrication Toolkit** plugin (JLCPCB format). They are written to `production/`, which is not tracked in git: regenerate them from the PCB before ordering.
