Name:           llamora-deps
Version:        0.0.1
Release:        %autorelease
Summary:        Hardware drivers and additional software for Llamora
License:        MIT
URL:            https://github.com/BeefAndPoultry/llamora-base

BuildRequires:  systemd-rpm-macros

# Firmware packages
Requires:       linux-firmware
Requires:       amd-gpu-firmware
Requires:       intel-gpu-firmware
Requires:       nvidia-gpu-firmware
Requires:       atheros-firmware
Requires:       b43-fwcutter
Requires:       b43-openfwwf
Requires:       brcmfmac-firmware
Requires:       iwlegacy-firmware
Requires:       iwlwifi-dvm-firmware
Requires:       iwlwifi-mvm-firmware
Requires:       libertas-firmware
Requires:       mt7xxx-firmware
Requires:       nxpwireless-firmware
Requires:       realtek-firmware
Requires:       tiwilink-firmware
Requires:       qcom-wwan-firmware
Requires:       intel-audio-firmware
Requires:       intel-vsc-firmware
Requires:       intel-lpmd
Requires:       intel-media-driver
Requires:       amd-ucode-firmware
Requires:       cirrus-audio-firmware
Requires:       dvb-firmware
Requires:       intel-npu-firmware
Requires:       iwlbluetooth-firmware
Requires:       iwlwifi-mld-firmware
Requires:       linux-firmware-whence
Requires:       liquidio-firmware
Requires:       mediatek-firmware
Requires:       mlxsw_spectrum-firmware
Requires:       mrvlprestera-firmware
Requires:       netronome-firmware
Requires:       qcom-accel-firmware
Requires:       qcom-firmware
Requires:       qed-firmware
Requires:       alsa-sof-firmware

# Graphics drivers
Requires:       mesa-vulkan-drivers
Requires:       intel-mediasdk
Requires:       intel-vpl-gpu-rt

# Network and hardware management
Requires:       NetworkManager
Requires:       NetworkManager-bluetooth
Requires:       fwupd
Requires:       usb_modeswitch
Requires:       usb_modeswitch-data
Requires:       thermald

# Bluetooth
Requires:       bluedevil

# Printing and scanning
Requires:       hplip
Requires:       ipp-usb
Requires:       system-config-printer-udev
Requires:       sane-backends
Requires:       sane-backends-drivers-cameras
Requires:       sane-backends-drivers-scanners
Requires:       cups
Requires:       plasma-print-manager

# TPM and hardware security
Requires:       tpm2-tools
Requires:       tpm2-tss-fapi
Requires:       udev-hid-bpf

# Audio
Requires:       jack-audio-connection-kit
Requires:       colord
Requires:       colord-kde

# Media players and codecs
Requires:       dragon
Requires:       elisa-player
Requires:       vlc
Requires:       kaffeine
Requires:       ffmpegthumbs

# Additional desktop apps
Requires:       7zip
Requires:       dolphin-plugins
Requires:       gwenview
Requires:       kde-gtk-config
Requires:       kdeplasma-addons
Requires:       kfind
Requires:       khelpcenter
Requires:       kio-admin
Requires:       kjournald
Requires:       kolourpaint
Requires:       kwrite
Requires:       okular
Requires:       flatpak
Requires:       plasma-discover-notifier
Requires:       plasma-discover-flatpak
Requires:       plasma-discover-offline-updates
Requires:       plasma-drkonqi
Requires:       plymouth
Requires:       samba
Requires:       samba-client
Requires:       samba-usershares
Requires:       spectacle
Requires:       systemd-oomd-defaults
Requires:       btrfs-assistant

# Fonts
Requires:       default-fonts

%description
Hardware drivers, firmware, and additional software packages for Llamora.
This includes graphics drivers, firmware packages, audio support, printing,
network management, and desktop applications.

%files

%changelog
* Fri Dec 04 2026 - 0.0.1
- Initial release with hardware drivers and additional software dependencies