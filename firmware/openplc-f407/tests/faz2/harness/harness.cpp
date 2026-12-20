// Host test harness: runs the firmware's generated PLC code and the real
// runtime_plc_cycle() scheduler with simulated digital I/O.
//
// Script (stdin), one command per line:
//   IN <i> <0|1>        set digital input i (PINMASK_DIN order -> %IX(i/8).(i%8))
//   SCAN <n>            run n scan cycles (each advances IEC time by base_tick_ns)
//   WAIT <ms>           run scans covering <ms> of PLC time (rounded up)
//   EXPECT <o> <0|1>    check digital output o (%QX(o/8).(o%8))
//   # ...               comment / test name
#include <cstdio>
#include <cstring>
#include <cstdint>
#include <string>
#include <iostream>
#include <sstream>

#include "openplc.h"
#include "defines.h"
#include "arduino_runtime_glue.h"
#include "openplc_retain.h"

IEC_BOOL *bool_input[MAX_DIGITAL_INPUT / 8][8] = {};
IEC_BOOL *bool_output[MAX_DIGITAL_OUTPUT / 8][8] = {};
IEC_UINT *int_input[MAX_ANALOG_INPUT] = {};
IEC_UINT *int_output[MAX_ANALOG_OUTPUT] = {};
IEC_REAL *real_input[MAX_REAL_INPUT] = {};
IEC_REAL *real_output[MAX_REAL_OUTPUT] = {};
IEC_UINT *int_memory[MAX_MEMORY_WORD] = {};
IEC_UDINT *dint_memory[MAX_MEMORY_DWORD] = {};
IEC_ULINT *lint_memory[MAX_MEMORY_LWORD] = {};

// Same behaviour as the firmware's weak defaults (openplc_retain_weak.cpp): no retain backend.
extern "C" {
openplc_retain_status_t openplc_retain_read(const char *, uint16_t, uint8_t *, uint16_t, uint16_t *out_len)
{
    if (out_len) *out_len = 0;
    return OPLC_RETAIN_UNSUPPORTED;
}
openplc_retain_status_t openplc_retain_write(const uint8_t *, uint16_t) { return OPLC_RETAIN_UNSUPPORTED; }
openplc_retain_status_t openplc_retain_flush(void) { return OPLC_RETAIN_UNSUPPORTED; }
}

static bool din[64];
static bool dout[64];

// Same indexing as the F407 HAL (stm32_f407vg_discovery.cpp).
void hardwareInit() {}
void updateInputBuffers()
{
    for (int i = 0; i < NUM_DISCRETE_INPUT; i++)
        if (bool_input[i / 8][i % 8] != NULL) *bool_input[i / 8][i % 8] = din[i];
}
void updateOutputBuffers()
{
    for (int i = 0; i < NUM_DISCRETE_OUTPUT; i++)
        if (bool_output[i / 8][i % 8] != NULL) dout[i] = *bool_output[i / 8][i % 8];
}

int main()
{
    runtime_bind_located_vars();
    runtime_discover_tasks();
    runtime_retain_init(PROGRAM_MD5);
    runtime_retain_load();
    hardwareInit();
    runtime_init_plc_state();

    const unsigned long long tick_ms = base_tick_ns / 1000000ULL;
    unsigned long long scans = 0;
    int fails = 0, checks = 0;
    std::string line, current = "(unnamed)";
    while (std::getline(std::cin, line)) {
        if (!line.empty() && line.back() == '\r') line.pop_back();
        std::istringstream ss(line);
        std::string cmd;
        if (!(ss >> cmd)) continue;
        if (cmd[0] == '#') { current = line.substr(1); continue; }
        if (cmd == "IN") { int i, v; ss >> i >> v; din[i] = v != 0; }
        else if (cmd == "SCAN" || cmd == "WAIT") {
            unsigned long long n; ss >> n;
            if (cmd == "WAIT") n = (n + tick_ms - 1) / tick_ms;
            for (unsigned long long k = 0; k < n; ++k) { runtime_plc_cycle(); ++scans; }
        } else if (cmd == "EXPECT") {
            int o, v; ss >> o >> v; ++checks;
            if ((dout[o] ? 1 : 0) != v) {
                ++fails;
                std::printf("FAIL [%s] t=%llums Q%d=%d expected %d\n", current.c_str(), scans * tick_ms, o, dout[o] ? 1 : 0, v);
            }
        }
    }
    std::printf("tick=%llums scans=%llu checks=%d fails=%d\n", tick_ms, scans, checks, fails);
    return fails == 0 ? 0 : 1;
}
