# Esp32-S3

[Back](../../Docs/index.md)

ssh to devel-11

## Workflow

### SDK 1

```bash
###  Create the workspace for esp-idf
cd ~/
mkdir esp-otbr
cd esp-otbr

###  Clone the Espressif SDK
git clone -b v5.3.1 --recursive https://github.com/espressif/esp-idf.git

###  Install and configure the SDK
cd esp-idf
./install.sh
. ./export.sh
```

### SDK 2

```bash
###  Establish the virtual environment
. ~/esp-otbr/esp-idf/export.sh  # Source the virtual environment

###  Clone the OTBR demo source code:
cd ~/esp-otbr
git clone -b v1.1 https://github.com/espressif/esp-thread-br.git


###
cd ~/esp-otbr/esp-idf/examples/openthread/ot_rcp/
idf.py set-target esp32h2
idf.py build
```

### Build firmware for Esp32-H2 - The thread radio

```bash
###  Establish the virtual environment
. ~/esp-otbr/esp-idf/export.sh  # Source the virtual environment

###  Build the H2 firmware
cd ~/esp-otbr/esp-idf/examples/openthread/ot_rcp
idf.py set-target esp32h2
idf.py build

### Results
Project build complete. To flash, run:
 idf.py flash
or
 idf.py -p PORT flash
or
 python -m esptool --chip esp32h2 -b 460800 --before default_reset --after hard_reset write_flash \
            --flash_mode dio --flash_size 2MB --flash_freq 48m \
            0x0 build/bootloader/bootloader.bin \
            0x8000 build/partition_table/partition-table.bin \
            0x10000 build/esp_ot_rcp.bin
or from the "/home/briank/esp-otbr/esp-idf/examples/openthread/ot_rcp/build" directory
 python -m esptool --chip esp32h2 -b 460800 --before default_reset --after hard_reset write_flash "@flash_args"



cd ~/esp-otbr/esp-thread-br/examples/basic_thread_border_router
idf.py set-target esp32s3
idf.py menuconfig

idf.py -p ttyACM0 flash monitor
```
