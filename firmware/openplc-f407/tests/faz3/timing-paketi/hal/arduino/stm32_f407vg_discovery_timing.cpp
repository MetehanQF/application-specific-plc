#include <stdlib.h>
extern "C" {
#include "openplc.h"
}
#include "Arduino.h"
#include "defines.h"

//OpenPLC HAL for STM32F407VG Discovery - TIMING TEST VARIANT (not for production use)
/******************PINOUT CONFIGURATION**************************
Same digital I/O as the F407 0.1.2 HAL:
Digital In:  PA0  - USER button                             (%IX0.0)
Digital Out: PD12 green, PD13 orange, PD14 red, PD15 blue  (%QX0.0 - %QX0.3)
Scan marker: PE10 (P1 pin 28, free I/O per UM1472 Table 5) HIGH from input read to output write.
Analog In slots carry timing statistics; their pins are never configured or read:
  %IW0 last exec us   %IW1 max exec us    %IW2 min interval us  %IW3 max interval us
  %IW4 late scans     %IW5 scan count     %IW6 average exec us (x1, EMA)
*****************************************************************/

//Create the I/O pin masks
uint8_t pinMask_DIN[] = {PINMASK_DIN};
uint8_t pinMask_AIN[] = {PINMASK_AIN};
uint8_t pinMask_DOUT[] = {PINMASK_DOUT};
uint8_t pinMask_AOUT[] = {PINMASK_AOUT};

extern unsigned long long base_tick_ns;

static uint32_t t_start;
static uint32_t t_prev_start;
static bool have_prev;
static uint32_t cyc_per_us;
static uint32_t st_last_exec, st_max_exec, st_min_int = 0xFFFFFFFFu, st_max_int, st_late, st_scans, st_avg_x16;

static inline uint16_t sat16(uint32_t v)
{
    return v > 0xFFFFu ? 0xFFFFu : (uint16_t)v;
}

void hardwareInit()
{
    // STM32duino defaults to 10-bit reads; 12-bit (0-4095) * 16 fills the 0-65535 %IW range.
    analogReadResolution(12);

    for (int i = 0; i < NUM_DISCRETE_INPUT; i++)
    {
        pinMode(pinMask_DIN[i], INPUT);
    }

    for (int i = 0; i < NUM_DISCRETE_OUTPUT; i++)
    {
        pinMode(pinMask_DOUT[i], OUTPUT);
    }

    for (int i = 0; i < NUM_ANALOG_OUTPUT; i++)
    {
        pinMode(pinMask_AOUT[i], OUTPUT);
    }

    pinMode(PE10, OUTPUT);
    digitalWriteFast(PE_10, LOW);

    // DWT cycle counter: one count per core clock (168 MHz).
    CoreDebug->DEMCR |= CoreDebug_DEMCR_TRCENA_Msk;
    DWT->CYCCNT = 0;
    DWT->CTRL |= DWT_CTRL_CYCCNTENA_Msk;
    cyc_per_us = SystemCoreClock / 1000000u;
}

void updateInputBuffers()
{
    const uint32_t now = DWT->CYCCNT;
    digitalWriteFast(PE_10, HIGH);
    t_start = now;

    if (have_prev)
    {
        // Unsigned difference stays correct across the 32-bit wrap (every ~25.6 s at 168 MHz).
        const uint32_t interval_us = (now - t_prev_start) / cyc_per_us;
        const uint32_t period_us = (uint32_t)(base_tick_ns / 1000ULL);
        if (interval_us < st_min_int) st_min_int = interval_us;
        if (interval_us > st_max_int) st_max_int = interval_us;
        if (interval_us > period_us + period_us / 10) st_late++;
    }
    t_prev_start = now;
    have_prev = true;

    for (int i = 0; i < NUM_DISCRETE_INPUT; i++)
    {
        if (bool_input[i / 8][i % 8] != NULL)
            *bool_input[i / 8][i % 8] = digitalRead(pinMask_DIN[i]);
    }

    const uint32_t stats[7] = {st_last_exec, st_max_exec, st_min_int == 0xFFFFFFFFu ? 0u : st_min_int, st_max_int,
                               st_late, st_scans & 0xFFFFu, st_avg_x16 / 16u};
    for (int i = 0; i < NUM_ANALOG_INPUT && i < 7; i++)
    {
        if (int_input[i] != NULL)
            *int_input[i] = sat16(stats[i]);
    }
}

void updateOutputBuffers()
{
    for (int i = 0; i < NUM_DISCRETE_OUTPUT; i++)
    {
        if (bool_output[i / 8][i % 8] != NULL)
            digitalWrite(pinMask_DOUT[i], *bool_output[i / 8][i % 8]);
    }
    for (int i = 0; i < NUM_ANALOG_OUTPUT; i++)
    {
        if (int_output[i] != NULL)
            analogWrite(pinMask_AOUT[i], (*int_output[i] / 256));
    }

    digitalWriteFast(PE_10, LOW);
    const uint32_t exec_us = (DWT->CYCCNT - t_start) / cyc_per_us;
    st_last_exec = exec_us;
    if (exec_us > st_max_exec) st_max_exec = exec_us;
    st_avg_x16 = st_scans == 0 ? exec_us * 16u : st_avg_x16 - st_avg_x16 / 16u + exec_us;
    st_scans++;
}
