import sys

s = open(sys.argv[1], encoding='utf-8').read()


def rep(a, b):
    global s
    assert a in s, a
    s = s.replace(a, b, 1)


BS = chr(92)
rep('int fails = 0, checks = 0;', 'int fails = 0, checks = 0; bool trace = false;')
rep("if (cmd[0] == '#') { current = line.substr(1); continue; }",
    "if (cmd[0] == '#') { current = line.substr(1); continue; }\n        if (cmd == \"TRACE\") { trace = true; continue; }")
rep('for (unsigned long long k = 0; k < n; ++k) { runtime_plc_cycle(); ++scans; }',
    'for (unsigned long long k = 0; k < n; ++k) {\n                runtime_plc_cycle(); ++scans;\n'
    '                if (trace) std::printf("T %llu %d %d %d %d %d' + BS + 'n", (scans - 1) * tick_ms, din[0] ? 1 : 0,'
    ' dout[0] ? 1 : 0, dout[1] ? 1 : 0, dout[2] ? 1 : 0, dout[3] ? 1 : 0);\n            }')
open(sys.argv[2], 'w', encoding='utf-8').write(s)
