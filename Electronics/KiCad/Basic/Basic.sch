EESchema Schematic File Version 4
EELAYER 30 0
EELAYER END
$Descr A2 23386 16535
encoding utf-8
Sheet 1 1
Title ""
Date ""
Rev ""
Comp ""
Comment1 ""
Comment2 ""
Comment3 ""
Comment4 ""
$EndDescr
$Comp
L Sensor:BME680 U?
U 1 1 6015D2E7
P 3000 1650
F 0 "U?" H 2571 1696 50  0000 R CNN
F 1 "BME680" H 2571 1605 50  0000 R CNN
F 2 "Package_LGA:Bosch_LGA-8_3x3mm_P0.8mm_ClockwisePinNumbering" H 4450 1200 50  0001 C CNN
F 3 "https://ae-bst.resource.bosch.com/media/_tech/media/datasheets/BST-BME680-DS001.pdf" H 3000 1450 50  0001 C CNN
	1    3000 1650
	1    0    0    -1
$EndComp
$Comp
L RF_Module:ESP32-WROOM-32 U1
U 1 1 6016E6C9
P 3350 5100
F 0 "U1" H 3350 6681 50  0000 C CNN
F 1 "ESP32-WROOM-32" H 3350 6590 50  0000 C CNN
F 2 "RF_Module:ESP32-WROOM-32" H 3350 3600 50  0001 C CNN
F 3 "https://www.espressif.com/sites/default/files/documentation/esp32-wroom-32_datasheet_en.pdf" H 3050 5150 50  0001 C CNN
	1    3350 5100
	1    0    0    -1
$EndComp
$Comp
L Sensor_Optical:LTR-303ALS-01 U?
U 1 1 601C445D
P 4650 1600
F 0 "U?" H 5094 1646 50  0000 L CNN
F 1 "LTR-303ALS-01" H 5094 1555 50  0000 L CNN
F 2 "OptoDevice:Lite-On_LTR-303ALS-01" H 4650 2050 50  0001 C CNN
F 3 "http://optoelectronics.liteon.com/upload/download/DS86-2013-0004/LTR-303ALS-01_DS_V1.pdf" H 4350 1950 50  0001 C CNN
	1    4650 1600
	1    0    0    -1
$EndComp
$Comp
L Sensor_Proximity:CNY70 U?
U 1 1 601C5926
P 6400 1600
F 0 "U?" H 6400 1917 50  0000 C CNN
F 1 "CNY70" H 6400 1826 50  0000 C CNN
F 2 "OptoDevice:Vishay_CNY70" H 6400 1400 50  0001 C CNN
F 3 "https://www.vishay.com/Docs/83751/cny70.pdf" H 6400 1700 50  0001 C CNN
	1    6400 1600
	1    0    0    -1
$EndComp
Text Notes 4400 950  0    50   ~ 0
Lux Sensor
Text Notes 6150 950  0    50   ~ 0
Proximity Sensor
Text Notes 2700 950  0    50   ~ 0
Temperature Humidity\nPressure Sensor
$Comp
L power:+3.3V #PWR?
U 1 1 601D1640
P 1150 1500
F 0 "#PWR?" H 1150 1350 50  0001 C CNN
F 1 "+3.3V" H 1165 1673 50  0000 C CNN
F 2 "" H 1150 1500 50  0001 C CNN
F 3 "" H 1150 1500 50  0001 C CNN
	1    1150 1500
	1    0    0    -1
$EndComp
$Comp
L power:+5V #PWR?
U 1 1 601D3AD6
P 1150 1900
F 0 "#PWR?" H 1150 1750 50  0001 C CNN
F 1 "+5V" H 1165 2073 50  0000 C CNN
F 2 "" H 1150 1900 50  0001 C CNN
F 3 "" H 1150 1900 50  0001 C CNN
	1    1150 1900
	1    0    0    -1
$EndComp
$Comp
L power:GND #PWR?
U 1 1 601D4BE9
P 1150 2300
F 0 "#PWR?" H 1150 2050 50  0001 C CNN
F 1 "GND" H 1155 2127 50  0000 C CNN
F 2 "" H 1150 2300 50  0001 C CNN
F 3 "" H 1150 2300 50  0001 C CNN
	1    1150 2300
	1    0    0    -1
$EndComp
Text GLabel 1400 1500 2    50   Output ~ 0
3.3v
Text GLabel 1400 1900 2    50   Output ~ 0
5v
Text GLabel 1400 2300 2    50   Output ~ 0
Gnd
Wire Wire Line
	1150 1900 1400 1900
Wire Wire Line
	1150 2300 1400 2300
Wire Wire Line
	1100 1500 1350 1500
Text GLabel 3200 2450 2    50   Output ~ 0
Gnd
Wire Wire Line
	3100 2250 3100 2450
Wire Wire Line
	3100 2450 3200 2450
Wire Wire Line
	2900 2250 2900 2450
Wire Wire Line
	2900 2450 3100 2450
Connection ~ 3100 2450
Text GLabel 4800 2200 2    50   Output ~ 0
Gnd
Wire Wire Line
	4650 2000 4650 2200
Wire Wire Line
	4650 2200 4800 2200
Text GLabel 3550 6750 2    50   Output ~ 0
Gnd
Wire Wire Line
	3350 6500 3350 6750
Wire Wire Line
	3350 6750 3550 6750
$EndSCHEMATC
