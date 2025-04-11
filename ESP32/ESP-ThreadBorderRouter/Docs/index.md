# Thread Border Router

[Back](./index.md)

| Ordering Code               | On-board Module | Flash | PSRAM | Description |
|:---------------------------:|:---------------:|------:|------:|:------------|
| ESP Thread BR-Zigbee GW     | ESP32-S3-WROOM-1 and ESP32-H2-MINI-1 | 8 MB | 2 MB | ESP Thread Border Router/Zigbee Gateway Board |
| ESP Thread BR-Zigbee GW_SUB | | | | ESP Thread Border Router/Zigbee Gateway Sub-Ethernet |

* [Ref-01](https://docs.espressif.com/projects/esp-thread-br/en/latest/)
* [Ref-02](https://www.matteralpha.com/how-to/how-to-build-a-thread-1-4-border-router)

## Install the toolkits

```sh
# The Prerequisites
sudo apt-get install \
    git \
    wget \
    flex \
    bison \
    gperf \
    python3 \
    python3-pip \
    python3-venv \
    cmake \
    ninja-build \
    ccache \
    libffi-dev \
    libssl-dev \
    dfu-util \
    libusb-1.0-0

# Our installation paths
mkdir -p NAS/Projects/Master-Project/Toolkits/clones/
cd NAS/Projects/Master-Project/Toolkits/clones/

cd ~
mkdir Workspaces
cd Workspaces

git clone --recursive https://github.com/espressif/esp-idf.git
cd esp-idf
git checkout v5.2.4   # or v5.3.1
rm -rf 
git submodule update --init --depth 1
./install.sh
. ./export.sh
cd ..
git clone --recursive https://github.com/espressif/esp-thread-br.git
# Now everything should be installed
```

## Build the development board images

This is for the espressif  ESP Thread Border Router/Zigbee Gateway Board v1.2
 with the  SubEthernetBoard attached.

The USB-C cable from the computer is plugged into the USB1 socket.

```sh
cd /NAS/Projects/Master-Project/Toolkits/clones/esp-idf/examples/openthread/ot_rcp
idf.py set-target esp32h2
idf.py build

cd /NAS/Projects/Master-Project/Toolkits/clones/esp-thread-br/examples/basic_thread_border_router
idf.py menuconfig
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
```
