# ESP-IDF Howto

[Back](index.md)

First the IDF needs to be installed and or updated.

I use the VM devel-11 for all the Esp32 stuff since it is a VM on the server in the office.
That way, I can connect the Esp32 devices to the USB or other programmer that are located in the office.
Remember to pass anu USB devices to the VM using the proxmox menu for devel-11.

```bash
# Install the prerequisites (Should be already done.)
sudo apt install \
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

# Go the the local master copy
cd /NAS/Projects/Master-Project/Toolkits/clones/esp-idf
git fetch --all --recurse-submodules

```