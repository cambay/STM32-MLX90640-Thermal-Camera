#ifndef MLX90640_Driver
#define MLX90640_Driver

extern float result[768]; 

void sensor_init(void);
int sensor_read_frame(void);

#endif 