# Drip Irrigation

[Back](../../Docs/index.md)

Something broke in updating node-red.
So we shall redo it here.

Note.
    Be sure that the user running node-red (briank) has been added to the groups gpio.
    Also, as a precaution, add briank to spi and i2c.",

## Relay Control Board

I have built two of these.

|Name        |Dr     |Pin  Board 41 | Pin  Board 51|
|:--------- |:------ |:----------   |:-----------  |
|Ground     |Output  |Pin 1 of 7    |Pin 1 of 7    |
|Front      |Output  |Pin 2 of 7    |Pin 2 of 7    |
|           |Input   |GPIO-19 Pin#35|GPIO-19 Pin#35|
|Citrus     |Output  |Pin 3 of 7    |Pin 3 of 7    |
|           |Input   |GPIO-06 Pin#31|GPIO-06 Pin#31|
|Lanai      |Output  |Pin 4 of 7    |Pin 4 of 7    |
|           |Input   |GPIO-13 Pin#33|GPIO-13 Pin#33|
|Pool       |Output  |Pin 5 of 7    |Pin 5 of 7    |
|           |Input   |GPIO-05 Pin#29|GPIO-05 Pin#29|
|Level A    |Output  |Pin 6 of 7    |Pin 6 of 7    |
|           |Input   |GPIO-21 Pin#40|GPIO-21 Pin#40|
|Level B    |Output  |Pin 7 of 7    |Pin 7 of 7    |
|           |Input   |GPIO-20 Pin#38|GPIO-20 Pin#38|
