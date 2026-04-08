from gpiozero import LED, Button

# Set up the LEDs and buttons
red_led = LED(17)
green_led = LED(22)
blue_led = LED(4)
red_button = Button(25)
green_button = Button(12)
blue_button = Button(16)

# Main loop to check button states and control LEDs
while True:
    #check if each button is pressed and turns on the corresponding LED 
    if red_button.is_pressed:
        red_led.on() 
    
    if green_button.is_pressed:
        green_led.on()

    if blue_button.is_pressed:
        blue_led.on()
    else:
        blue_led.off()
        red_led.off()
        green_led.off()