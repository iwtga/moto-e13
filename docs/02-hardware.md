# Moto E13 (sabahl) hardware notes

Read from a retail XT2345-3 (India, PVT) without root, plus the device tree in the matching firmware.
**Live** = driver bound or value reported on the phone. **DT** = only described in the device tree. **Inferred** = reasoned.

| Part | Finding | Basis |
|---|---|---|
| SoC | Unisoc T606 / UMS9230 (`qogirl6`), 2x A75 + 6x A55, 1.612 GHz max | Live |
| Board | `sprd,ums9230-1h10-go`, factory project `m170` (Longcheer) | Live / DT |
| Kernel | 5.4.210-android12-9, arm64, Treble, VNDK 33 | Live |
| PMIC | SC2730 (fuel gauge, Type-C, vibrator, RTC, codec) | Live |
| Storage | eMMC, `201d0000.sdio`; A/B, dynamic partitions | Live |
| GPU | Mali at `23100000`, `mali_kbase` | Live |
| Display | 720x1600, 60 Hz, 4-lane DSI video mode, 68x152 mm | Live / DT |
| Panel | ILI9882Q (BOE); NT36528 (Tianma) is the alternative | Inferred from touch driver |
| Panel bias | OCP2131, i2c 5-003e | Live |
| Touch | ILITEK TDDI, spi3.0, IRQ GPIO 144, reset GPIO 145 | Live / DT |
| Charger | SGM41513, i2c 5-001a; BQ2560x alternative at 0x6b | Live / DT |
| Rear camera | 4160x3120; S5K3L6 (Truly) or SC1300CS (Holitech) | Resolution live, sensor not determined |
| Front camera | 2592x1944; HI556 (Truly) or SC520CS (Holitech) | Resolution live, sensor not determined |
| Flash | OCP8135B, PWM driven, enable GPIO 112 | DT |
| Speaker amp | UCP1301, i2c 0x58 | DT |
| SAR sensor | AW9610x, i2c 3-0012 | DT |
| NFC | `pn544` driver is bound at 2-0028, but Android reports no NFC feature | Live |
| Fingerprint | Microarray AFS121 node, but Android reports no fingerprint feature | Live / DT |

The NFC and fingerprint entries look like shared board support rather than fitted parts on this unit.

## Panel timings (DT)
| | ILI9882Q BOE | NT36528 Tianma |
|---|---|---|
| Pixel clock | 96 MHz | 96 MHz |
| H front / back / sync | 32 / 90 / 12 | 75 / 75 / 10 |
| V front / back / sync | 238 / 26 / 8 | 182 / 32 / 2 |

Both work out to about 60 Hz. Lane bit clock: 905 Mbit/s.
