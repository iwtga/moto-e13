# "Motorola software update keeps stopping" on the Moto E13

**Seen on:** XT2345-3 (`sabahl`), build TLAS33.105-285-7, Android 13, `com.motorola.ccc.ota` 33.00.044.
Not tested on other units, regions or builds.

## Fix
With USB debugging on:

    adb shell dumpsys deviceidle whitelist +com.motorola.ccc.ota

Undo with `-com.motorola.ccc.ota`. A factory reset also removes it. The Settings equivalent should be
setting the updater's battery usage to Unrestricted (not tested; the app may not be listed there).

Result here: 2 crashes in 12 s when opening System update before the change, 0 after, and the update check completed.

## Cause
1. The app has `targetSdkVersion=33`. From target 31, exact alarms need `SCHEDULE_EXACT_ALARM` or `USE_EXACT_ALARM`.
2. Its manifest requests 35 permissions, and neither of those is among them.
3. `PollingManagerService.scheduleTask()` calls `setExactAndAllowWhileIdle()` without `canScheduleExactAlarms()` or a
   try/catch, so the `SecurityException` kills the process:

       SecurityException: Caller com.motorola.ccc.ota needs to hold android.permission.SCHEDULE_EXACT_ALARM
       or android.permission.USE_EXACT_ALARM to set exact alarms.
         at com.motorola.ccc.ota.env.PollingManagerService.scheduleTask(PollingManagerService.java:400)

4. A second crash follows on some restarts: `shutdown()` calls `AlarmManager.cancel(mPendingIntent)` while
   `mPendingIntent` is still null (`NullPointerException: cancel() called with a null PendingIntent`).

Clearing cache or force stopping cannot help, because the missing permission is in the APK.
Apps on the battery-optimisation allowlist are exempt from the check. After the fix, `dumpsys alarm` shows the
updater's alarm with `exactAllowReason=allow-listed`.

## What Motorola should change
Declare `USE_EXACT_ALARM` or `SCHEDULE_EXACT_ALARM` (or use inexact alarms), and null-check `mPendingIntent` in
`shutdown()`. The app has 23 exact-alarm calls in 13 files, so one patched call is not enough.

## Unknown
Whether every E13 on this build crashes, or only once the updater reaches this polling path.
