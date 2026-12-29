# State of the Moto E13 (sabahl) for open source

A snapshot of what is and isn't possible on the Motorola Moto E13
(`sabahl`, XT2345, Unisoc T606 / UMS9230), with links. Last reviewed
**2026-12-29**. Corrections welcome via an issue.

## Summary

| Area | State | Notes / links |
|---|---|---|
| Bootloader unlock | **Possible, free** | Via CVE-2022-38694; no paid tool needed. [exploit](https://github.com/MotorolaE13/CVE-2022-38694_unlock_bootloader) |
| Root | **Works after unlock** | Magisk, patching the stock `boot.img`. |
| Kernel source (GPL) | **Published** | Motorola released the 16 missing modules on request. [modules](https://github.com/MotorolaMobilityLLC/sprd-kernel-modules-common-camera), [kernel](https://github.com/MotorolaMobilityLLC/kernel-sprd) |
| Custom recovery (TWRP) | **Source tree exists, untested** | First buildable-from-source tree. [tree](https://github.com/iwtga/android_device_motorola_sabahl) |
| GSI (Treble) | **Reported working after unlock** | Community reports; arm64 a/b, vndk per the firmware. Not independently verified here. |
| LineageOS / full ROM | **None** | No device-specific port. |
| Mainline Linux / postmarketOS | **Device tree exists, untested** | First DT for the E13, derived from stock. [port](https://github.com/iwtga/sabahl-mainline) |
| Stock firmware | **Available** | lolinet mirror; see [firmware notes](03-firmware.md). |

## Hardware at a glance

See [hardware](02-hardware.md) for detail. Key facts that matter for porting:

- **SoC:** Unisoc T606 (UMS9230, `qogirl6`), 8× Cortex-A55/A75, Mali-G57.
- **Storage:** eMMC (mmcblk0; some E13 units are UFS). **USB:** Type-C, MUSB controller (`sprd,ums9230-musb`).
- **PMIC:** SC2730. **Charger:** TI bq25601 (0x6b). **Battery:** ~4915/4775 mAh (dual-sourced).
- **Display + touch are dual-sourced** — each unit has one of:
  - ILITEK **ILI9882Q** panel (BOE) + ILITEK SPI touch, or
  - Novatek **NT36528** panel (Tianma) + Novatek SPI touch.
  Both panels are 720×1600 DSI video-mode. No mainline panel driver yet.

## What still needs doing (and what it needs)

Ordered by value. Everything here needs an **unlocked device you can
reflash** — these are not doable on a phone that must stay stock.

1. **Boot-test the TWRP image** and the mainline device tree, and report back.
2. **Write a DRM panel driver** for ILI9882Q and/or NT36528 (720×1600).
   The UMS9230 DPU/DSI support is already in the
   [ums9230-mainline](https://codeberg.org/ums9230-mainline) fork; only the
   panel is missing. Compare `panel-ilitek-ili9882t.c` and `chipone,icnl9916`.
3. **Mainline the SPI touch** (ilitek / novatek NVT-ts-spi) — no driver exists.
4. **A GSI compatibility report** (what works on a current arm64 GSI).

## Mainlining context

The T606/UMS9230 is being mainlined by the
[ums9230-mainline](https://codeberg.org/ums9230-mainline) project (kernel +
U-Boot forks) and postmarketOS ships a `linux-postmarketos-unisoc-ums9230`
kernel. Booting is done by chainloading U-Boot. The lead device is the
Reeder S19 Max Pro S / Jolla C2; the E13 is a close sibling.
