// Name:     poe.c
// Updated:  2025-03-04

#include <stdio.h>
#include <string.h>
#include <stdlib.h>

#include "sdkconfig.h"

#include "esp_console.h"
#include "esp_event.h"
#include "esp_vfs_fat.h"
#include "esp_wifi.h"
#include "ethernet_init.h"
#include "esp_err.h"
#include "esp_log.h"
#include "nvs_flash.h"
#include "sdmmc_cmd.h"

#include "poe.h"

void app_main(void) {
    initialize_nvs();

    /*--- Initialize Network ---*/
    ESP_ERROR_CHECK(esp_event_loop_create_default());

    /* Initialize WiFi */
    initialize_wifi();
    
    /* Initialize Ethernet */
    initialize_eth();

    /*--- Initialize Console ---*/
    esp_console_repl_t *repl = NULL;
    esp_console_repl_config_t repl_config = ESP_CONSOLE_REPL_CONFIG_DEFAULT();

}

// ### END DBK
