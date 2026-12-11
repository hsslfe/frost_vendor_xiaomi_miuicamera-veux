# MiuiCamera patches

The stock camera APK (4.5.003090.0) stays in `../prebuilt/`.

- `MiuiCamera.cv.zst`: binary patch used by Soong.
- `source/`: the 14 patches for Apktool-decoded camera sources, in order.
- `../patcher.py`: verifies the stock APK and delta, reconstructs the APK and
  checks the resulting SHA-256 before Soong signs it with the platform key.

The normal ROM build applies the binary patch automatically. No Apktool,
manual patching or extra host packages are required during the build; Soong
provides the Python launcher and host zstd.

To edit the camera sources, decode the stock APK with Apktool 2.12.1
(`d -r`), create a Git repository in the decoded directory and commit the
stock files. Apply the patches in `source/` in numerical order with
`git am`, then rebuild with Apktool. If the camera changes, regenerate the
binary delta and update the checksums in `patcher.py` together. The source
patches are not patches for this vendor checkout.
