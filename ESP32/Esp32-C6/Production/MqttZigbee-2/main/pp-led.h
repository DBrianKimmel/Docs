// Name:     pp-led.h
// Updated:  2025-03-08

#ifndef PP_LED_INCLUDED
#define PP_LED_INCLUDED

#include "driver/gpio.h"

// THese gpio definitions are for the Seeed Esp32-C6 development board
#define MZ2_BLINK_GPIO_PIN 15  // GPIO pin number where the LED is connected
#define MZ2_BUTTON_GPIO_PIN 2  // GPIO pin number where the button is connected

void led_setup_pins(void);
void button_setup_pins(void);

#endif

// ### END DBK

