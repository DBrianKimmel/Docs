// Name:     pp-led.h
// Updated:  2025-03-08

#include "esp_timer.h"

#include "pp-led.h"

// Variables to track the button state
int mz2_led_state = 0;
int mz2_last_button_state = 1; // Assume unpressed at the start

int mz2_debounce_delay = 50; // Debounce delay in milliseconds
unsigned long mz2_last_debounce_time = 0; // Timestamp of the last detected state change


// Setup the Led
// Configure the GPIO pin as output
void led_setup_pins(void) {
    esp_rom_gpio_pad_select_gpio(MZ2_BLINK_GPIO_PIN);  // Select GPIO pin for use
    gpio_set_direction(MZ2_BLINK_GPIO_PIN, GPIO_MODE_OUTPUT);  // Set the GPIO as an output pin
}

// Configure the GPIO pin for Button as input
void button_setup_pins(void) {
    esp_rom_gpio_pad_select_gpio(MZ2_BUTTON_GPIO_PIN);
    gpio_set_direction(MZ2_BUTTON_GPIO_PIN, GPIO_MODE_INPUT);
}

// Read the current state of the button
void get_mz2_button_state_debounced() {
    int mz2_button_state = gpio_get_level(MZ2_BUTTON_GPIO_PIN);

    // Check if the button state has changed from the last loop
    if (mz2_button_state != mz2_last_button_state) {
        // Update the debounce timer with the current time in milliseconds
        mz2_last_debounce_time = esp_timer_get_time() / 1000;
    }

    // Check if the button state has remained stable beyond the debounce delay
    if ((esp_timer_get_time() / 1000 - mz2_last_debounce_time) > mz2_debounce_delay) {

        // If the stable state is "pressed" (LOW), toggle the LED
        if (mz2_button_state == 0) {
            mz2_led_state = !mz2_led_state; // Change the LED state
            gpio_set_level(MZ2_BLINK_GPIO_PIN, mz2_led_state); // Update the LED
        }
    }

    // Check if the button has been pressed (falling edge)
    if (mz2_last_button_state == 1 && mz2_button_state == 0) {
        mz2_led_state = !mz2_led_state; // Toggle the LED state
        gpio_set_level(MZ2_BLINK_GPIO_PIN, mz2_led_state); // Update LED
    }

    // Update the last button state
    mz2_last_button_state = mz2_button_state;
}


// ### END DBK
