$(call inherit-product, $(SRC_TARGET_DIR)/product/core_64_bit_only.mk)
$(call inherit-product, $(SRC_TARGET_DIR)/product/full_base_telephony.mk)

# Build with GApps by default
TARGET_BUILD_GAPPS := true

# Device
$(call inherit-product, device/motorola/sanders/device.mk)

# YAAP
$(call inherit-product, vendor/yaap/config/common_full_phone.mk)

PRODUCT_BRAND := motorola
PRODUCT_DEVICE := sanders
PRODUCT_MANUFACTURER := motorola
PRODUCT_MODEL := Moto G (5S) Plus
PRODUCT_NAME := yaap_sanders

TARGET_BOOT_ANIMATION_RES := 1080

PRODUCT_BUILD_PROP_OVERRIDES += \
    BuildFingerprint="motorola/sanders/sanders:8.1.0/OPSS28.65-36-11-4/b6557:user/release-keys" \
    BuildDesc="sanders-user 8.1.0 OPSS28.65-36-11-4 b6557 release-keys" \
    DeviceName=sanders
