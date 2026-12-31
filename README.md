# STM32 Thermal Camera

32x24 thermal camera using an STM32F446RE and an MLX90640 sensor. Reads the sensor over I2C and streams to a Python viewer over UART at 921600 baud using 8n1, about 8 FPS.

![Handprint seen by the camera](docs/handprint.jpg)

## Wiring

SCL to PB6, SDA to PB7, power from 3V3.

## Viewer

    pip install pyserial numpy opencv-python
    python3 viewer/IR_viewer.py

## Credits

Temperature math uses Melexis's MLX90640 library.

## Steps for setup

1. Fork or clone this repo. The pins are already configured in `IR_camera.ioc`, so you don't have to set them up yourself.
2. Wire up the sensor (see Wiring above) and plug in the Nucleo over USB.
3. Open the folder in VS Code with the STM32Cube extension, then build and flash.
4. Run the viewer. It looks for the board on `/dev/ttyACM0`, so change that at the bottom of `IR_viewer.py` if yours is different.

If you'd rather configure it from scratch in STM32CubeMX: I2C1 on PB6 (SCL) and PB7 (SDA) in Fast Mode (400 kHz), and USART2 on PA2 (TX) and PA3 (RX) at 921600 baud. Then click 'Generate Code' in the top right.

![Pin configuration in STM32CubeMX](docs/STM32CubeMX_pin_config.png)


## Idealized conditions vs. experimental validation 

Provided the parameters of 921600 Baud at 8Hz from the MLX90640, we can visualize the theoretical FPS under perfect conditions (I2C throughput, signal transmission, opencv) with the following graph: 

! [](/docs/uart_theoretical_fps_delay.png) 

In practice, my sample capture of one entire frame showed approximately 3072bytes in ~33.6ms, which is roughly 0.8% off from the 33.33ms model! 

! [](/docs/33.6ms_delay_actualized.png)

With the comparison of bits & frames visualized here: 

! [](/docs/UART_frames_and_bits_openhantek.png)


