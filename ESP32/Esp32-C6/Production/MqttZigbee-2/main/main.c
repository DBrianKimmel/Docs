// Name:     main.c
// Updated:  2025-03-02

#include <stdio.h>
#include <stdlib.h>

#include "esp_timer.h"
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"

#include "esp_chip_info.h"
#include "esp_flash.h"
#include "esp_system.h"

#include "esp_log.h"

#include "pp-led.h"
#include "pp-wifi.h"

// Definitions
static const char *TAG = "MqttZigbee-2";

void app_main(void) {

    // Setup Section.
    ESP_LOGI(TAG, "DBK-01 - Starting main");


    printf("Hello world!\n");

    /* Print chip information */
    esp_chip_info_t chip_info;
    uint32_t flash_size;
    esp_chip_info(&chip_info);
    printf("This is %s chip with %d CPU core(s), %s%s%s%s, ",
           CONFIG_IDF_TARGET,
           chip_info.cores,
           (chip_info.features & CHIP_FEATURE_WIFI_BGN) ? "WiFi/" : "",
           (chip_info.features & CHIP_FEATURE_BT) ? "BT" : "",
           (chip_info.features & CHIP_FEATURE_BLE) ? "BLE" : "",
           (chip_info.features & CHIP_FEATURE_IEEE802154) ? ", 802.15.4 (Zigbee/Thread)" : "");

           unsigned major_rev = chip_info.revision / 100;
           unsigned minor_rev = chip_info.revision % 100;
           printf("silicon revision v%d.%d, ", major_rev, minor_rev);
           if(esp_flash_get_size(NULL, &flash_size) != ESP_OK) {
               printf("Get flash size failed");
               return;
           }

           printf("%" PRIu32 "MB %s flash\n", flash_size / (uint32_t)(1024 * 1024),
                  (chip_info.features & CHIP_FEATURE_EMB_FLASH) ? "embedded" : "external");

           printf("Minimum free heap size: %" PRIu32 " bytes\n", esp_get_minimum_free_heap_size());



    // Setup the leds and buttons
    led_setup_pins();
    button_setup_pins();

    // wifi_init_sta();

    // Loop Section.

    while (1) {

        // // Read the current state of the button
        // int button_state = gpio_get_level(BUTTON_GPIO_PIN);

       // // Check if the button state has remained stable beyond the debounce delay
        // if ((esp_timer_get_time() / 1000 - last_debounce_time) > debounce_delay) {

        //     // If the stable state is "pressed" (LOW), toggle the LED
        //     if (button_state == 0) {
        //         led_state = !led_state; // Change the LED state
        //         gpio_set_level(BLINK_GPIO_PIN, led_state); // Update the LED
        //     }
        // }

        // // Check if the button has been pressed (falling edge)
        // if (last_button_state == 1 && button_state == 0) {
        //     led_state = !led_state; // Toggle the LED state
        //     gpio_set_level(BLINK_GPIO_PIN, led_state); // Update LED
        // }

        // // Update the last button state
        // last_button_state = button_state;

        // Small delay to reduce CPU usage
        vTaskDelay(10 / portTICK_PERIOD_MS);
    } // while true
} // app_main

// ### END DBK
