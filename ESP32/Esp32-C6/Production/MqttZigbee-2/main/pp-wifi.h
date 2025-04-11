// Name:     pp_wifi.h
// Updated:  2025-03-03

#ifndef PP_WIFI_INCLUDED
#define PP_WIFI_INCLUDED

#include "esp_mac.h"
#include "esp_event.h"



/**
    Sets the Wi-Fi hardware to the Station Mode.

   @return nothing

 */
void wifi_init_sta(void);


/**
 * @brief A event handler for wi-fi
 *
 * @param arg LED strip configuration
 * @param event_base RMT specific configuration
 * @param event_id Returned LED strip handle
 * @param event_data Returned LED strip handle
 *
 * @return nothing
 */
static void event_handler(
              void* arg,
              esp_event_base_t event_base,
              int32_t event_id,
              void* event_data);


/**
 * @brief An Initilizer for Station Mode
 *
 * @return nothing
 */
void wifi_init_sta(void);

#endif

// END DBK

