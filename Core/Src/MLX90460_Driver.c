#include <stdio.h>
#include <stdbool.h>
#include "MLX90460_Driver.h" //Custom driver I wrote 
#include "MLX90640_API.h" //library written to simplify the temperature sensor acquisition 
//#include "MLX90640_I2C_Driver.h"
#include "MLX90640_I2C_Driver.h"
#include "main.h"
#include "stm32f4xx_hal_i2c.h"


#define MLX_ADDR 0x33
extern I2C_HandleTypeDef hi2c1; 
uint16_t eeData[832]; //EEPROM data extracted from MLX90640 (size 16bit int unsigned)

static paramsMLX90640 params;
float ε = 0.95f; //epsilon is the emissivity 

int MLX90640_I2CRead(uint8_t slaveAddr, uint16_t startAddress, uint16_t nMemAddressRead, uint16_t *data){
    int validated = HAL_I2C_Mem_Read(&hi2c1, slaveAddr << 1, startAddress,I2C_MEMADD_SIZE_16BIT, (uint8_t *) data, nMemAddressRead * 2, 100); 
    if(validated != HAL_OK){
        return -1; 
    }
    //BYTE SWAP 
    //STM32 reads little endian & MLX sends over Big endian 
    for(int j = 0; j < nMemAddressRead; j++){ 
        uint16_t swap = data[j] << 8 | data[j] >> 8;
        data[j] = swap; 
    }
//
    return 0; 
}

int MLX90640_I2CWrite(uint8_t slaveAddr, uint16_t writeAddress, uint16_t data){
    //1111111122222222
    uint8_t highByte = data >> 8; 
    uint8_t lowByte = data; 
    uint8_t bytes[2]; 
    bytes[0] = highByte; 
    bytes[1] = lowByte; 
    int validated = HAL_I2C_Mem_Write(&hi2c1, slaveAddr << 1, writeAddress,I2C_MEMADD_SIZE_16BIT, bytes,  2, 100); 
     if(validated != HAL_OK){
        return -1; 
    }
    return 0; 
}

uint32_t RR_delay = 0; //refresh rate delay//

float result[768]; 
static uint16_t frameData[834]; 
void sensor_init(){

    HAL_Delay(80); //Required DELAY after POR 
    //MLX90640_SetRefreshRate();

    HAL_Delay(RR_delay); 
    int HAL_I2C_Status = MLX90640_DumpEE(MLX_ADDR, eeData); 
    do
    {
        HAL_I2C_Status = MLX90640_DumpEE(MLX_ADDR, eeData); 
    }
    while (HAL_I2C_Status < 0);
    MLX90640_ExtractParameters(eeData, &params);  
    int status = MLX90640_GetFrameData(MLX_ADDR, frameData); 
    while(status < 0){
        status = MLX90640_GetFrameData(MLX_ADDR, frameData); 
    }
    printf("Success. Proceed."); 
    
    float tr = MLX90640_GetTa(frameData, &params) - 8.0f; 
	MLX90640_CalculateTo(frameData, &params, ε, tr, result); //calculates object temperature (Abs)
    //logic for result 



    //MLX90640_I2CRead(uint8_t slaveAddr, uint16_t startAddress, uint16_t nMemAddressRead, uint16_t *data){
    uint8_t slaveAddr = 0x33; //51 in dec 
   // MLX90640_I2CRead(0x33, ); 
   

    
}
