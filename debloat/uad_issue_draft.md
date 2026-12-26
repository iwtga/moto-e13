# Draft: pkg(scope): Moto E13 (Unisoc, Android 13 Go, Jio) unlisted packages

Drafted with AI assistance (Claude) from APK manifests, decompiled code and package paths on one XT2345-3.
**Removal was not tested**, so ratings are cautious proposals. Five more unlisted packages are already in #1476.

- Package name: `com.rjio.slc`
- List: Carrier
- Removal: Unsafe
- Description: Device SecureLock (JioSubsidyLock). Jio's carrier subsidy lock.
Enrolled as Android Device Owner on subsidised Jio phones, so it can enforce policies on the whole device. While it is Device Owner, Android blocks removing it.
It disables itself after Jio's server ends the subsidy. If it is still active, contact Jio.

- Package name: `com.jio.myjio`
- List: Carrier
- Removal: Recommended
- Description: MyJio. Jio account, recharge and services app. Available on Google Play.

- Package name: `com.glance.lockscreenMLite`
- List: Oem
- Removal: Recommended
- Description: Glance. Shows content and ads on the lock screen.

- Package name: `com.longcheer.fst`
- List: Oem
- Removal: Advanced
- Description: FST. Factory tool by Longcheer (the manufacturer) showing eFuse state and PayJoy device-lock information.
Only opened by dialler code 248607, and does nothing by default outside Latin American builds.

- Package name: `com.ape.setupwizard`
- List: Oem
- Removal: Advanced
- Description: Moto Setup. Motorola's first-boot setup wizard. Used again only after a factory reset.

- Package name: `com.lc.motorola.coresettingsext`
- List: Oem
- Removal: Advanced
- Description: MotoLegalSettings. Shows Motorola's legal information page in Settings.

- Package name: `com.lc.motorola.android.providers.chromehomepageoverlay`
- List: Oem
- Removal: Advanced
- Description: Overlay for Motorola's Chrome home page provider (default home page).

- Package name: `com.android.providers.partnerbookmarksoverlay`
- List: Oem
- Removal: Advanced
- Description: Static resource overlay. Target: com.android.providers.partnerbookmarks. Preloaded browser bookmarks.

- Package name: `com.motorola.launcher3.overlay`
- List: Oem
- Removal: Expert
- Description: Static resource overlay. Target: com.motorola.launcher3.

- Package name: `com.unisoc`
- List: Oem
- Removal: Unsafe
- Description: Unisoc framework resources (unisoc-res.apk). Used by the system framework.

- Package name: `com.unisoc.auto_generated_rro_product__`
- List: Oem
- Removal: Unsafe
- Description: Static resource overlay. Target: com.unisoc.

- Package name: `android.unisoc_framework_res.overlay`
- List: Oem
- Removal: Unsafe
- Description: Unisoc overlay for the Android framework resources.

- Package name: `android.go_unisoc_framework_res.overlay`
- List: Oem
- Removal: Unsafe
- Description: Unisoc overlay for the Android framework resources on Android Go devices.

- Package name: `android.overlay.systemui.go`
- List: Oem
- Removal: Expert
- Description: Static resource overlay. Target: com.android.systemui. Android Go settings.

- Package name: `com.android.wifi.unidialog`
- List: Oem
- Removal: Expert
- Description: UniWifiDialog. Dialogs shown by Unisoc's Wi-Fi service.

- Package name: `com.android.wifi.uniresources`
- List: Oem
- Removal: Unsafe
- Description: ServiceUniWifiResources. Resources for Unisoc's Wi-Fi service.

- Package name: `com.google.android.go.networkstack`
- List: Google
- Removal: Unsafe
- Description: Android Go version of com.google.android.networkstack. Provides IP services and connectivity checks.

- Package name: `com.google.android.go.networkstack.overlay`
- List: Google
- Removal: Unsafe
- Description: Overlay for com.google.android.go.networkstack.

- Package name: `com.google.android.go.captiveportallogin`
- List: Google
- Removal: Advanced
- Description: Android Go version of com.google.android.captiveportallogin. Login pages on public Wi-Fi.

- Package name: `com.google.android.go.overlay.captiveportallogin`
- List: Google
- Removal: Expert
- Description: Static resource overlay. Target: android. Selects the Android Go captive portal login app.

- Package name: `com.google.android.go.documentsui`
- List: Google
- Removal: Unsafe
- Description: Android Go version of com.google.android.documentsui. System file picker used by other apps.

- Package name: `com.google.android.overlay.gmsconfig.go`
- List: Google
- Removal: Expert
- Description: Static resource overlay. Target: android. Google defaults for Android Go.

- Package name: `com.google.android.overlay.gmsconfig.gallerygo`
- List: Google
- Removal: Expert
- Description: Static resource overlay. Target: android. Google defaults for Gallery Go.

- Package name: `com.google.android.overlay.gmsconfig.searchgo`
- List: Google
- Removal: Expert
- Description: Static resource overlay. Target: android. Google defaults for Google Go search.

- Package name: `com.google.mainline.go.primary`
- List: Google
- Removal: Expert
- Description: Metadata for Google Play system updates (primary module train) on Android Go. Contains no activities, services or receivers.

- Package name: `com.google.mainline.go.telemetry`
- List: Google
- Removal: Advanced
- Description: Android Go version of com.google.mainline.telemetry. Contains no activities, services or receivers.

