# Kernel source for TLAS33.105-285-7

Motorola publishes the E13 kernel in [kernel-sprd](https://github.com/MotorolaMobilityLLC/kernel-sprd):

| Tag | Kernel tree | External `modules/` |
|---|---|---|
| `MMI-TLA33.105-226-2` (2023 build) | yes | yes |
| `MMI-TLAS33.105-290-7` (2025 build) | yes | **no** |

There is no tag for 285-7, but 290-7 appears to be the same kernel:
- Both report kernel commit `5debd08bbf29` (290-7 according to kernel-sprd issue #17).
- `ums9230.dts` compiles to a tree with no differences from the phone's base device tree.
- `m170-overlay.dts` compiles to a file **byte-identical** to the overlay this phone uses (dtbo index 0).
  `ums9230-1h10_go-overlay.dts` matches index 1.

`m170-overlay.dts` is therefore the E13 board file. The device tree sources are the same in the 2023 tag, so they do not
show which tag is closer; the commit ID does.

## Missing driver source
The firmware ships 171 modules, all built as `5.4.210-android12-9-g5debd08bbf29-ab912`. These 16 are loaded on the
phone and declare a GPL licence, but have no source in the 2025 tag:

| Module | Image | Licence in module | Path in MMI-TLA33.105-226-2 |
|---|---|---|---|
| `sprd_camera.ko` | vendor_boot | GPL | `modules/common/camera/core` |
| `sprd_cpp.ko` | vendor_boot | GPL | `modules/common/camera/cpp` |
| `sprd_flash_drv.ko` | vendor_boot | GPL | `modules/common/camera/flash/flash_drv` |
| `flash_ic_ocp8135b.ko` | vendor_boot | GPL | `modules/common/camera/flash/ocp8135b` |
| `mmdvfs.ko` | vendor_dlkm | GPL v2 | `modules/common/camera/mmdvfs` |
| `sprd_camsys_pw_domain.ko` | vendor_boot | GPL v2 | `modules/common/camera/power` |
| `sprd_sensor.ko` | vendor_boot | GPL | `modules/common/camera/sensor` |
| `lcd_bias.ko` | vendor_boot | GPL | `modules/kernel5.4/display/lcd_bias` |
| `mali_kbase.ko` | vendor_dlkm | GPL | `modules/kernel5.4/gpu/natt` |
| `microarray_fp.ko` | vendor_boot | GPL | `modules/kernel5.4/input/fingerprint/microarray` |
| `focaltech_ft8756_spi_ts.ko` | vendor_boot | GPL v2 | `modules/kernel5.4/input/touchscreen/focaltech_ft8756_spi` |
| `ilitek.ko` | vendor_boot | GPL | `modules/kernel5.4/input/touchscreen/ilitek_9882q` |
| `tp_nt36528.ko` | vendor_boot | GPL | `modules/kernel5.4/input/touchscreen/tp_nt36528` |
| `sprdbt_tty.ko` | vendor_dlkm | GPL | `modules/kernel5.4/wcn/bluetooth/driver` |
| `sprd_fm.ko` | vendor_dlkm | GPL | `modules/kernel5.4/wcn/fm/driver` |
| `sprd_wlan_combo.ko` | vendor_dlkm | GPL, GPL v2 | `modules/kernel5.4/wcn/wlan/wlan_combo` |

Method: module names were matched to build rules in each tag, then checked by filename. The kernel has not been built.
Until the 2025 versions appear, the 2023 `modules/` folder is the closest starting point.
