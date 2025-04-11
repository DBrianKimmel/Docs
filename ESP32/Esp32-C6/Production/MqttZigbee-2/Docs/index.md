# MqttZigbee-2

[Back](../../../Docs/index.md)

This is my attempt at creating an Esp32 device.

* HP RISC-V processor:
    * Clock speed: up to 160 MHz
    * Four stage pipeline
    * CoreMark® score: 464.36 CoreMark；2.90
    * CoreMark/MHz (160 MHz)
* LP RISC-V processor:
    * Clock speed: up to 20 MHz
    * Two stage pipeline
* L1 cache: 32 KB
* ROM: 320 KB
* HP SRAM: 512 KB
* LP SRAM: 16 KB
* Supported SPI protocols: SPI, Dual SPI, Quad SPI, QPI interfaces that allow connection to flash and other SPI devices off the chip’s package
* Flash controller with cache is supported
* Flash in-Circuit Programming (ICP) is supported

Flash Ram       4M
DIRAM           452K
LP SEAM         16K

This is esp32c6 chip with 1 CPU core(s), WiFi/BLE, 802.15.4 (Zigbee/Thread), silicon revision v0.1, 4MB external flash
Minimum free heap size: 471084 bytes


## ESP-IDF Partition Table

| Name     | Type | SubType | Offset   | Size | Flags |
| nvs      | data | nvs     | 0x9000   | 24K  |       |
| phy_init | data | phy     | 0xf000   | 4K   |       |
| factory  | app  | factory | 0x10000  | 1M   |       |

## Topics

* [Wi-Fi Modes](WiFi-Modes.md)

## Videos

[1](https://www.youtube.com/watch?v=XDDcS7HQNlI)
