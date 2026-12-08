#
# Copyright (C) 2026 The LineageOS Project
#
# SPDX-License-Identifier: Apache-2.0
#

import common

CHECK_DEVICE_SH = """#!/sbin/sh
#
# Copyright (C) 2026 The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

sku=$(getprop ro.boot.hardware.sku)

if [ "$sku" = "XT1802" ]; then
    echo "DTV variant detected ($sku) - keeping DTV files"
    exit 0
fi

echo "Non-DTV variant detected ($sku) - removing DTV files"

is_product_mounted() {
    grep -q ' /product ' /proc/mounts 2>/dev/null
}

mounted=0
if ! is_product_mounted; then
    mkdir -p /product
    mount /dev/block/mapper/product /product 2>/dev/null || mount /product 2>/dev/null
    if is_product_mounted; then
        mounted=1
    fi
fi

mount -o remount,rw /product 2>/dev/null

if is_product_mounted && [ -w /product ]; then
    rm -rf /product/app/DTVPlayer
    rm -rf /product/app/DTVService
    rm -f  /product/lib64/libdtvhal.so
    rm -f  /product/lib64/libdtvtuner.so
    rm -f  /product/etc/permissions/sku_XT1802/com.motorola.hardware.dtv.xml
    rm -f  /product/etc/permissions/sku_XT1802/mot_dtv_permissions.xml
    rmdir  /product/etc/permissions/sku_XT1802 2>/dev/null

    if [ "$mounted" -eq 1 ]; then
        umount /product 2>/dev/null
    fi
    echo "DTV files removed successfully"
else
    echo "Warning: /product is not mounted rw in recovery"
    if [ "$mounted" -eq 1 ]; then
        umount /product 2>/dev/null
    fi
fi

exit 0
"""


def FullOTA_InstallEnd(info):
    OTA_InstallEnd(info)


def IncrementalOTA_InstallEnd(info):
    OTA_InstallEnd(info)


def OTA_InstallEnd(info):
    info.script.Print("Configuring device-specific features...")
    common.ZipWriteStr(
        info.output_zip,
        "install/bin/check_device.sh",
        CHECK_DEVICE_SH,
        perms=0o755,
    )
    info.script.AppendExtra(
        'package_extract_file("install/bin/check_device.sh", "/tmp/check_device.sh");'
    )
    info.script.AppendExtra(
        'set_metadata("/tmp/check_device.sh", "uid", 0, "gid", 0, "mode", 0755);'
    )
    info.script.AppendExtra(
        'ifelse(run_program("/sbin/sh", "/tmp/check_device.sh") == "0", '
        'ui_print("Device-specific configuration completed."), '
        'run_program("/system/bin/sh", "/tmp/check_device.sh"));'
    )
    info.script.AppendExtra('delete("/tmp/check_device.sh");')
