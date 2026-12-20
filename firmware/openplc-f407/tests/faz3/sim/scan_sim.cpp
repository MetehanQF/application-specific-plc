// Host simulation of the Baremetal scan scheduler with a virtual micros() clock.
//
// loop()/scheduler()/setupCycleDelay() below copy resources/sources/Baremetal/Baremetal.ino
// (DEBUGGER_ENABLED, no MODBUS_ENABLED branch) line for line; runtime_plc_cycle() and the
// PLC program are the real generated firmware sources. Only time is simulated:
//   - every loop() pass costs LOOP_US,
//   - every PLC scan costs exec_us (added at the end of updateOutputBuffers()),
//   - a pending debugger request costs resp_bytes * 10 bits / 115200 baud when mbtask() answers it
//     (Baremetal answers with port->write() + port->flush(), which blocks until sent).
//
// Usage: scan_sim <scenario>   (nominal | debug_small | debug_large | transient | sustained | wrap)
#include <cstdio>
#include <cstdint>
#include <cstring>
#include <vector>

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

extern "C" {
openplc_retain_status_t openplc_retain_read(const char *, uint16_t, uint8_t *, uint16_t, uint16_t *out_len)
{
    if (out_len) *out_len = 0;
    return OPLC_RETAIN_UNSUPPORTED;
}
openplc_retain_status_t openplc_retain_write(const uint8_t *, uint16_t) { return OPLC_RETAIN_UNSUPPORTED; }
openplc_retain_status_t openplc_retain_flush(void) { return OPLC_RETAIN_UNSUPPORTED; }
}

// ---------------------------------------------------------------- virtual time
static uint32_t vclock;          // what micros() returns (wraps like the real one)
static uint64_t real_us;         // monotonic simulated time since boot
static void advance(uint32_t us) { vclock += us; real_us += us; }
static unsigned long micros() { return vclock; }

struct Scenario {
    const char *name;
    uint32_t exec_us;            // cost of one PLC scan
    uint32_t resp_bytes;         // debugger response size, 0 = no debugger
    uint32_t poll_ms;            // time from one response to the next request
    uint64_t spike_at_ms;        // one extra-long scan at this time (0 = none)
    uint32_t spike_us;
    uint32_t start_clock;        // initial micros() value (wrap test)
};
static Scenario sc;
static const uint32_t LOOP_US = 2;

// ---------------------------------------------------------------- I/O + measurements
static bool din[8], dout[8];
static std::vector<uint64_t> scan_start;
static uint64_t q0_rise_ms = 0, spike_done = 0;
static std::vector<uint64_t> q3_rise;
static bool last_q3 = false, last_q0 = false;

void hardwareInit() {}
void updateInputBuffers()
{
    scan_start.push_back(real_us);
    din[0] = real_us >= 1000000ULL && real_us < 4000000ULL;   // button held 1.0 s .. 4.0 s
    for (int i = 0; i < NUM_DISCRETE_INPUT; i++)
        if (bool_input[i / 8][i % 8] != NULL) *bool_input[i / 8][i % 8] = din[i];
}
void updateOutputBuffers()
{
    for (int i = 0; i < NUM_DISCRETE_OUTPUT; i++)
        if (bool_output[i / 8][i % 8] != NULL) dout[i] = *bool_output[i / 8][i % 8];
    uint32_t cost = sc.exec_us;
    if (sc.spike_at_ms && !spike_done && real_us >= sc.spike_at_ms * 1000ULL) { cost += sc.spike_us; spike_done = 1; }
    advance(cost);
    if (dout[0] && !last_q0 && q0_rise_ms == 0) q0_rise_ms = real_us / 1000ULL;
    if (dout[3] && !last_q3) q3_rise.push_back(real_us);
    last_q0 = dout[0];
    last_q3 = dout[3];
}

// ---------------------------------------------------------------- debugger model
static uint64_t next_request_us = 500000ULL;   // editor connects at 0.5 s
static void mbtask()
{
    if (sc.resp_bytes == 0 || real_us < next_request_us) return;
    advance((uint32_t)((uint64_t)sc.resp_bytes * 10ULL * 1000000ULL / 115200ULL));
    next_request_us = real_us + sc.poll_ms * 1000ULL;
}

// ---------------------------------------------------------------- copied from Baremetal.ino
unsigned long scan_cycle;
unsigned long last_run = 0;
bool first_cycle = false;

void setupCycleDelay(unsigned long long cycle_time)
{
    scan_cycle = (uint32_t)(cycle_time / 1000);
    last_run = micros();
}

void scheduler()
{
    runtime_plc_cycle();
    mbtask();
    runtime_apply_located_forces();
    if (!first_cycle)
    {
        first_cycle = true;
        last_run = micros() - scan_cycle;
    }
}

void loop()
{
    if ((micros() - last_run) >= scan_cycle)
    {
        scheduler();
        last_run += scan_cycle;
    }
    if ((micros() - last_run) >= 10000)
    {
        mbtask();
    }
    runtime_apply_located_forces();
}
// ---------------------------------------------------------------- end of copy

int main(int argc, char **argv)
{
    const char *want = argc > 1 ? argv[1] : "nominal";
    const Scenario all[] = {
        {"nominal", 50, 0, 0, 0, 0, 0},
        {"debug_small", 50, 40, 100, 0, 0, 0},
        {"debug_large", 50, 272, 100, 0, 0, 0},
        {"transient", 50, 0, 0, 2000, 100000, 0},
        {"sustained", 25000, 0, 0, 0, 0, 0},
        {"wrap", 50, 0, 0, 0, 0, 0xFFFFFFFFu - 2500000u},
    };
    bool found = false;
    for (const Scenario &s : all)
        if (std::strcmp(s.name, want) == 0) { sc = s; found = true; }
    if (!found) { std::printf("unknown scenario\n"); return 2; }

    vclock = sc.start_clock;
    runtime_bind_located_vars();
    runtime_discover_tasks();
    runtime_retain_init(PROGRAM_MD5);
    runtime_retain_load();
    hardwareInit();
    runtime_init_plc_state();
    setupCycleDelay(base_tick_ns);

    while (real_us < 6000000ULL) { loop(); advance(LOOP_US); }

    const uint32_t period = (uint32_t)(base_tick_ns / 1000ULL);
    uint64_t imin = UINT64_MAX, imax = 0, sum = 0; size_t late = 0, burst = 0, maxburst = 0;
    for (size_t i = 1; i < scan_start.size(); i++) {
        uint64_t d = scan_start[i] - scan_start[i - 1];
        imin = d < imin ? d : imin; imax = d > imax ? d : imax; sum += d;
        if (d > period + period / 10) late++;
        burst = d < period / 2 ? burst + 1 : 0;
        maxburst = burst > maxburst ? burst : maxburst;
    }
    uint64_t blink = q3_rise.size() > 2 ? (q3_rise.back() - q3_rise[1]) / (q3_rise.size() - 2) : 0;
    std::printf("SCENARIO %s exec=%u resp=%u poll=%u spike=%llu@%llu start_clock=%u\n", sc.name, sc.exec_us,
                sc.resp_bytes, sc.poll_ms, (unsigned long long)sc.spike_us, (unsigned long long)sc.spike_at_ms,
                sc.start_clock);
    std::printf("scans=%zu expected=%llu interval_us min=%llu max=%llu avg=%llu late=%zu max_back_to_back=%zu\n",
                scan_start.size(), (unsigned long long)(6000000ULL / period), (unsigned long long)imin,
                (unsigned long long)imax, (unsigned long long)(sum / (scan_start.size() - 1)), late, maxburst);
    std::printf("TON(2s) q0 rise at %llu ms (button at 1000 ms, ideal 3000)\n", (unsigned long long)q0_rise_ms);
    std::printf("blink q3 period %llu us (ideal 1000000)\n", (unsigned long long)blink);
    return 0;
}
