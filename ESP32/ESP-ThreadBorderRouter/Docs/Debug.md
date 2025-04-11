# Debug log

[Back](./index.md)

```bash
SPIWP:0xee
mode:DIO, clock div:1
load:0x3fce2810,len:0x178c
load:0x403c8700,len:0x4
load:0x403c8704,len:0xc10
load:0x403cb700,len:0x2dc0
entry 0x403c8904
I (26) boot: ESP-IDF v5.3.1 2nd stage bootloader
I (26) boot: compile time Apr  4 2025 13:07:38
I (26) boot: Multicore bootloader
I (27) boot: chip revision: v0.2
I (27) boot.esp32s3: Boot SPI Speed : 80MHz
I (27) boot.esp32s3: SPI Mode       : DIO
I (27) boot.esp32s3: SPI Flash Size : 4MB
I (27) boot: Enabling RNG early entropy source...
I (28) boot: Partition Table:
I (28) boot: ## Label            Usage          Type ST Offset   Length
I (28) boot:  0 nvs              WiFi data        01 02 00009000 00006000
I (29) boot:  1 otadata          OTA data         01 00 0000f000 00002000
I (29) boot:  2 phy_init         RF data          01 01 00011000 00001000
I (29) boot:  3 ota_0            OTA app          00 10 00020000 00190000
I (30) boot:  4 ota_1            OTA app          00 11 001b0000 00190000
I (30) boot:  5 web_storage      Unknown data     01 82 00340000 00019000
I (31) boot:  6 rcp_fw           Unknown data     01 82 00359000 000a0000
I (31) boot: End of partition table
I (31) esp_image: segment 0: paddr=00020020 vaddr=3c110020 size=59dach (368044) map
I (98) esp_image: segment 1: paddr=00079dd4 vaddr=3fc9b100 size=05564h ( 21860) load
I (103) esp_image: segment 2: paddr=0007f340 vaddr=40374000 size=00cd8h (  3288) load
I (104) esp_image: segment 3: paddr=00080020 vaddr=42000020 size=104dach (1068460) map
I (296) esp_image: segment 4: paddr=00184dd4 vaddr=40374cd8 size=163ech ( 91116) load
I (326) boot: Loaded app from partition at offset 0x20000
I (326) boot: Disabling RNG early entropy source...
I (327) cpu_start: Multicore app
I (336) cpu_start: Pro cpu start user code
I (336) cpu_start: cpu freq: 160000000 Hz
I (336) app_init: Application information:
I (336) app_init: Project name:     esp_ot_br
I (337) app_init: App version:      v1.1
I (337) app_init: Compile time:     Apr  4 2025 13:08:53
I (337) app_init: ELF file SHA256:  a531ec925...
I (337) app_init: ESP-IDF:          v5.3.1
I (337) efuse_init: Min chip rev:     v0.0
I (337) efuse_init: Max chip rev:     v0.99
I (338) efuse_init: Chip rev:         v0.2
I (338) heap_init: Initializing. RAM available for dynamic allocation:
I (338) heap_init: At 3FCB0648 len 000390C8 (228 KiB): RAM
I (338) heap_init: At 3FCE9710 len 00005724 (21 KiB): RAM
I (339) heap_init: At 3FCF0000 len 00008000 (32 KiB): DRAM
I (339) heap_init: At 600FE100 len 00001EE8 (7 KiB): RTCRAM
I (340) spi_flash: detected chip: gd
I (340) spi_flash: flash io: dio
W (340) spi_flash: Detected size(8192k) larger than the size in the binary image header(4096k). Using the size in the binary image header.
I (341) sleep: Configure to isolate all GPIO pins in sleep state
I (342) sleep: Enable automatic switching of GPIO sleep configuration
I (343) main_task: Started on CPU0
I (353) main_task: Calling app_main()
I (403) mdns_mem: mDNS task will be created from internal RAM
I (403) RCP_UPDATE: RCP: using update sequence 0
I (413) uart: ESP_INTR_FLAG_IRAM flag not set while CONFIG_UART_ISR_IN_IRAM is enabled, flag updated
I (413) OPENTHREAD: spinel UART interface initialization completed
I (413) main_task: Returned from app_main()
W(413) OPENTHREAD:[W] P-SpinelDrive-: Error processing frame: Drop
W(413) OPENTHREAD:[W] P-SpinelDrive-: Error processing frame: Drop
I(413) OPENTHREAD:[I] P-SpinelDrive-: co-processor reset: RESET_POWER_ON
E(413) OPENTHREAD:[C] P-SpinelDrive-: Software reset co-processor successfully
E(433) OPENTHREAD:[C] P-RadioSpinel-: RCP is missing required capabilities:
E(433) OPENTHREAD:[C] Platform------: CheckRadioCapabilities() at radio_spinel.cpp:245: RadioSpinelIncompatible

abort() was called at PC 0x42007a0e on core 0
--- 0x42007a0e: syscall_not_implemented_aborts at /home/briank/esp-otbr/esp-idf/components/newlib/syscalls.c:27

Backtrace: 0x40375b9e:0x3fcbcab0 0x4037e4d9:0x3fcbcad0 0x4038668a:0x3fcbcaf0 0x42007a0e:0x3fcbcb60 0x420efd45:0x3fcbcb80 0x4206fd05:0x3fcbcba0 0x42070112:0x3fcbcbe0 0x4204effd:0x3fcbcc10 0x4204eba0:0x3fcbcc60 0x4204d82d:0x3fcbcc90 0x4201b019:0x3fcbccc0
```
