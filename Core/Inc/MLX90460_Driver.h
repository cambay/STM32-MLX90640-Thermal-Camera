#ifndef MLX90460_Driver
#define MLX90460_Driver

extern float result[768]; 

void sensor_init(void);
int sensor_read_frame(void);

#endif 