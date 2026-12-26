# Firmware analysis: TLAS33.105-285-7

Archive: `XT2345-3_SABAHL_RETIN_13_SHIPPING_sabahl_g-user-TLAS33.105-285-7_0208_SIGNED_fastboot.zip` on
mirrors.lolinet.com (`/firmware/lenomola/2023/sabahl/official/RETIN/`), an unofficial mirror.

## Is it genuine?
Yes, for every partition covered by verified boot. The digest computed from the archive's images equals
`ro.boot.vbmeta.digest` on a locked retail phone in green state:

    33217acbfd47939ded407c376b502242a51e3d27390986d143db5fccfa2c61ba

Reproduce with AOSP `avbtool calculate_vbmeta_digest` (chained images must be named after their partitions, e.g.
`l_modem.img`). This check does not cover the SPL, LK, `sml` or `tos` images. Files were fetched singly with
`scripts/remote_zip.py`, avoiding the full download.

## Boot images
| Image | Contents |
|---|---|
| boot | header v4, GKI kernel (uncompressed arm64), small LZ4 ramdisk, patch level 2025-02 |
| vendor_boot | header v4, 4K pages, one LZ4 vendor ramdisk (23.8 MB), DTB |
| dtbo | 6 overlays |
| vendor_dlkm | EROFS |

vbmeta: SHA256_RSA4096, rollback index 8. Vendor command line includes `console=ttyS1,115200n8`.
`vendor_boot` holds the recovery ramdisk (there is no recovery partition), which is what a TWRP tree must target.

## Device tree overlays
| Index | Board |
|---|---|
| **0** | **UMS9230-1H10-GO, used by this phone** |
| 1 | UMS9230-1H10-GO, variant |
| 2 | UMS9230 1H10 |
| 3 | UMS9230-4H10-GO |
| 4 | UMS9230 4H10 |
| 5 | UMS9230 6H10 |

Index 0 is confirmed by `ro.boot.dtbo_idx=0` and by comparing node names: base + overlay 0 contains all 857 live
nodes; every other overlay lacks at least 11.

## Useful next steps
- Buildable TWRP tree from these header values.
- Mainline board file: start from the community UMS9230 port, then add the panel timings and GPIOs in `02-hardware.md`.
