# PR Annotation: 3257233619

## 📊 PR Metadata

- **PR ID:** 3257233619
- **PR Number:** #2537
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/commaai/opendbc/pull/2537

## 📈 Code Change Statistics

- **Files Changed:** 6
  - Source files: 6
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +876 / -570 (total churn: 1446)
- **File types:** .py:2|.h:1|.cc:1|.pyx:1

---

## 📝 PR Title

```
CANPacker: python rewrite
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

opendbc/can/__init__.py|opendbc/can/packer.py|opendbc/can/SConscript|opendbc/can/common.h|opendbc/can/packer.cc|opendbc/can/packer_pyx.pyx

---

## 🔧 Code Patches (Full Diffs)

@@ -1,5 +1,8 @@
 from opendbc.can.parser_pyx import CANParser, CANDefine
 assert CANParser, CANDefine
 
-from opendbc.can.packer_pyx import CANPacker
+try:
+  from opendbc.can.packer import CANPacker
+except Exception:  # fallback to compiled version if available
+  from opendbc.can.packer_pyx import CANPacker
 assert CANPacker
---FILE---
@@ -0,0 +1,443 @@
+# Python implementation of CANPacker
+from __future__ import annotations
+import os
+import math
+from dataclasses import dataclass
+from typing import Callable, Dict, Optional
+
+__all__ = ["CANPacker"]
+
+DBC_CACHE: Dict[str, "DBC"] = {}
+
+
+class SignalType:
+    DEFAULT = 0
+    COUNTER = 1
+    HONDA_CHECKSUM = 2
+    TOYOTA_CHECKSUM = 3
+    BODY_CHECKSUM = 4
+    VOLKSWAGEN_MQB_MEB_CHECKSUM = 5
+    XOR_CHECKSUM = 6
+    SUBARU_CHECKSUM = 7
+    CHRYSLER_CHECKSUM = 8
+    HKG_CAN_FD_CHECKSUM = 9
+    FCA_GIORGIO_CHECKSUM = 10
+    TESLA_CHECKSUM = 11
+
+
+@dataclass
+class Signal:
+    name: str
+    start_bit: int
+    msb: int
+    lsb: int
+    size: int
+    is_signed: bool
+    factor: float
+    offset: float
+    is_little_endian: bool
+    type: int = SignalType.DEFAULT
+    calc_checksum: Optional[Callable[[int, "Signal", bytearray], int]] = None
+
+
+@dataclass
+class Msg:
+    name: str
+    address: int
+    size: int
+    sigs: Dict[str, Signal]
+
+
+@dataclass
+class DBC:
+    name: str
+    msgs: Dict[int, Msg]
+    addr_to_msg: Dict[int, Msg]
+    name_to_msg: Dict[str, Msg]
+
+
+# ***** checksum functions *****
+
+def honda_checksum(address: int, sig: Signal, d: bytearray) -> int:
+    s = 0
+    extended = address > 0x7FF
+    addr = address
+    while addr:
+        s += addr & 0xF
+        addr >>= 4
+    for i in range(len(d)):
+        x = d[i]
+        if i == len(d) - 1:
+            x >>= 4
+        s += (x & 0xF) + (x >> 4)
+    s = 8 - s
+    if extended:
+        s += 3
+    return s & 0xF
+
+
+def toyota_checksum(address: int, sig: Signal, d: bytearray) -> int:
+    s = len(d)
+    addr = address
+    while addr:
+        s += addr & 0xFF
+        addr >>= 8
+    for i in range(len(d) - 1):
+        s += d[i]
+    return s & 0xFF
+
+
+def subaru_checksum(address: int, sig: Signal, d: bytearray) -> int:
+    s = 0
+    addr = address
+    while addr:
+        s += addr & 0xFF
+        addr >>= 8
+    for i in range(1, len(d)):
+        s += d[i]
+    return s & 0xFF
+
+
+def chrysler_checksum(address: int, sig: Signal, d: bytearray) -> int:
+    checksum = 0xFF
+    for j in range(len(d) - 1):
+        curr = d[j]
+        shift = 0x80
+        for _ in range(8):
+            bit_sum = curr & shift
+            temp_chk = checksum & 0x80
+            if bit_sum:
+                bit_sum = 0x1C
+                if temp_chk:
+                    bit_sum = 1
+                checksum = (checksum << 1) & 0xFF
+                temp_chk = checksum | 1
+                bit_sum ^= temp_chk
+            else:
+                if temp_chk:
+                    bit_sum = 0x1D
+                checksum = (checksum << 1) & 0xFF
+                bit_sum ^= checksum
+            checksum = bit_sum & 0xFF
+            shift >>= 1
+    return (~checksum) & 0xFF
+
+
+def xor_checksum(address: int, sig: Signal, d: bytearray) -> int:
+    checksum = 0
+    checksum_byte = sig.start_bit // 8
+    for i in range(len(d)):
+        if i != checksum_byte:
+            checksum ^= d[i]
+    return checksum
+
+
+def body_checksum(address: int, sig: Signal, d: bytearray) -> int:
+    crc = 0xFF
+    poly = 0xD5
+    for i in range(len(d) - 2, -1, -1):
+        crc ^= d[i]
+        for _ in range(8):
+            if crc & 0x80:
+                crc = ((crc << 1) ^ poly) & 0xFF
+            else:
+                crc = (crc << 1) & 0xFF
+    return crc
+
+
+def volkswagen_mqb_meb_checksum(address: int, sig: Signal, d: bytearray) -> int:
+    crc = 0xFF
+    for i in range(1, len(d)):
+        crc ^= d[i]
+        crc = CRC8H2F[crc]
+    counter = d[1] & 0x0F
+    const = VOLKSWAGEN_MQB_MEB_CONSTANTS.get(address)
+    if const:
+        crc ^= const[counter]
+        crc = CRC8H2F[crc]
+    else:
+        pass
+    return crc ^ 0xFF
+
+# crc lookup tables
+CRC8H2F = []
+CRC8J1850 = []
+CRC16_XMODEM = []
+
+
+def _gen_crc8_table(poly: int) -> list[int]:
+    table = []
+    for i in range(256):
+        crc = i
+        for _ in range(8):
+            if crc & 0x80:
+                crc = ((crc << 1) ^ poly) & 0xFF
+            else:
+                crc = (crc << 1) & 0xFF
+        table.append(crc)
+    return table
+
+
+def _gen_crc16_table(poly: int) -> list[int]:
+    table = []
+    for i in range(256):
+        crc = i << 8
+        for _ in range(8):
+            if crc & 0x8000:
+                crc = ((crc << 1) ^ poly) & 0xFFFF
+            else:
+                crc = (crc << 1) & 0xFFFF
+        table.append(crc)
+    return table
+
+
+CRC8H2F = _gen_crc8_table(0x2F)
+CRC8J1850 = _gen_crc8_table(0x1D)
+CRC16_XMODEM = _gen_crc16_table(0x1021)
+
+VOLKSWAGEN_MQB_MEB_CONSTANTS: Dict[int, list[int]] = {
+    0x40:  [0x40]*16,
+    0x86:  [0x86]*16,
+    0x9F:  [0xF5]*16,
+    0xAD:  [0x3F,0x69,0x39,0xDC,0x94,0xF9,0x14,0x64,0xD8,0x6A,0x34,0xCE,0xA2,0x55,0xB5,0x2C],
+    0x0DB: [0x09,0xFA,0xCA,0x8E,0x62,0xD5,0xD1,0xF0,0x31,0xA0,0xAF,0xDA,0x4D,0x1A,0x0A,0x97],
+    0xFC:  [0x77,0x5C,0xA0,0x89,0x4B,0x7C,0xBB,0xD6,0x1F,0x6C,0x4F,0xF6,0x20,0x2B,0x43,0xDD],
+    0xFD:  [0xB4,0xEF,0xF8,0x49,0x1E,0xE5,0xC2,0xC0,0x97,0x19,0x3C,0xC9,0xF1,0x98,0xD6,0x61],
+    0x101: [0xAA]*16,
+    0x102: [0xD7,0x12,0x85,0x7E,0x0B,0x34,0xFA,0x16,0x7A,0x25,0x2D,0x8F,0x04,0x8E,0x5D,0x35],
+    0x106: [0x07]*16,
+    0x10B: [0x77,0x5C,0xA0,0x89,0x4B,0x7C,0xBB,0xD6,0x1F,0x6C,0x4F,0xF6,0x20,0x2B,0x43,0xDD],
+}
+
+
+def hkg_can_fd_checksum(address: int, sig: Signal, d: bytearray) -> int:
+    crc = 0
+    for i in range(2, len(d)):
+        crc = ((crc << 8) ^ CRC16_XMODEM[(crc >> 8) ^ d[i]]) & 0xFFFF
+    crc = ((crc << 8) ^ CRC16_XMODEM[(crc >> 8) ^ ((address >> 0) & 0xFF)]) & 0xFFFF
+    crc = ((crc << 8) ^ CRC16_XMODEM[(crc >> 8) ^ ((address >> 8) & 0xFF)]) & 0xFFFF
+    if len(d) == 8:
+        crc ^= 0x5F29
+    elif len(d) == 16:
+        crc ^= 0x041D
+    elif len(d) == 24:
+        crc ^= 0x819D
+    elif len(d) == 32:
+        crc ^= 0x9F5B
+    return crc
+
+
+def fca_giorgio_checksum(address: int, sig: Signal, d: bytearray) -> int:
+    crc = 0
+    for i in range(len(d) - 1):
+        crc ^= d[i]
+        crc = CRC8J1850[crc]
+    if address == 0xDE:
+        return crc ^ 0x10
+    elif address == 0x106:
+        return crc ^ 0xF6
+    elif address == 0x122:
+        return crc ^ 0xF1
+    else:
+        return crc ^ 0x0A
+
+
+def tesla_checksum(address: int, sig: Signal, d: bytearray) -> int:
+    checksum = (address & 0xFF) + ((address >> 8) & 0xFF)
+    checksum_byte = sig.start_bit // 8
+    for i in range(len(d)):
+        if i != checksum_byte:
+            checksum += d[i]
+    return checksum & 0xFF
+
+
+def tesla_setup_signal(sig: Signal, dbc_name: str, line_num: int) -> None:
+    if sig.name.endswith("Counter"):
+        sig.type = SignalType.COUNTER
+    elif sig.name.endswith("Checksum"):
+        sig.type = SignalType.TESLA_CHECKSUM
+        sig.calc_checksum = tesla_checksum
+
+
+# ***** DBC parser *****
+BO_RE = re.compile(r"^BO_ (\w+) (\w+) *: (\w+) (\w+)")
+SG_RE = re.compile(r"^SG_ (\w+) : (\d+)\|(\d+)@(\d)([+-]) \(([0-9.+\-eE]+),([0-9.+\-eE]+)\) \([0-9.+\-eE]+\|[0-9.+\-eE]+\) \".*\" .*")
+SGM_RE = re.compile(r"^SG_ (\w+) (\w+) *: (\d+)\|(\d+)@(\d)([+-]) \(([0-9.+\-eE]+),([0-9.+\-eE]+)\) \([0-9.+\-eE]+\|[0-9.+\-eE]+\) \".*\" .*")
+
+
+def parse_dbc(path: str) -> DBC:
+    name = os.path.basename(path).replace('.dbc', '')
+    with open(path) as f:
+        lines = f.readlines()
+
+    checksum_state = get_checksum_state(name)
+    be_bits = [j + i * 8 for i in range(64) for j in range(7, -1, -1)]
+    msgs: Dict[int, Msg] = {}
+    addr_to_msg: Dict[int, Msg] = {}
+    name_to_msg: Dict[str, Msg] = {}
+    address = 0
+    signals_temp: Dict[int, Dict[str, Signal]] = {}
+    for line_num, line in enumerate(lines, 1):
+        line = line.strip()
+        if line.startswith('BO_ '):
+            m = BO_RE.match(line)
+            if not m:
+                continue
+            address = int(m.group(1), 0)
+            msg_name = m.group(2)
+            size = int(m.group(3), 0)
+            sigs = {}
+            msgs[address] = Msg(msg_name, address, size, sigs)
+            addr_to_msg[address] = msgs[address]
+            name_to_msg[msg_name] = msgs[address]
+            signals_temp[address] = sigs
+        elif line.startswith('SG_ '):
+            m = SG_RE.search(line)
+            offset = 0
+            if not m:
+                m = SGM_RE.search(line)
+                if not m:
+                    continue
+                offset = 1
+            sig_name = m.group(1)
+            start_bit = int(m.group(2+offset))
+            size = int(m.group(3+offset))
+            is_little_endian = m.group(4+offset) == '1'
+            is_signed = m.group(5+offset) == '-'
+            factor = float(m.group(6+offset))
+            offset_val = float(m.group(7+offset))
+
+            if is_little_endian:
+                lsb = start_bit
+                msb = start_bit + size - 1
+            else:
+                idx = be_bits.index(start_bit)
+                lsb = be_bits[idx + size - 1]
+                msb = start_bit
+
+            sig = Signal(sig_name, start_bit, msb, lsb, size, is_signed, factor, offset_val, is_little_endian)
+            set_signal_type(sig, checksum_state, name, line_num)
+            signals_temp[address][sig_name] = sig
+    for addr, sigs in signals_temp.items():
+        msgs[addr].sigs = sigs
+    dbc = DBC(name, msgs, addr_to_msg, name_to_msg)
+    return dbc
+
+
+@dataclass
+class ChecksumState:
+    checksum_size: int
+    counter_size: int
+    checksum_start_bit: int
+    counter_start_bit: int
+    little_endian: bool
+    checksum_type: int
+    calc_checksum: Optional[Callable[[int, Signal, bytearray], int]]
+    setup_signal: Optional[Callable[[Signal, str, int], None]] = None
+
+
+def get_checksum_state(dbc_name: str) -> Optional[ChecksumState]:
+    if dbc_name.startswith(('honda_', 'acura_')):
+        return ChecksumState(4, 2, 3, 5, False, SignalType.HONDA_CHECKSUM, honda_checksum)
+    elif dbc_name.startswith(('toyota_', 'lexus_')):
+        return ChecksumState(8, -1, 7, -1, False, SignalType.TOYOTA_CHECKSUM, toyota_checksum)
+    elif dbc_name.startswith('hyundai_canfd_generated'):
+        return ChecksumState(16, -1, 0, -1, True, SignalType.HKG_CAN_FD_CHECKSUM, hkg_can_fd_checksum)
+    elif dbc_name.startswith(('vw_mqb', 'vw_mqbevo', 'vw_meb')):
+        return ChecksumState(8, 4, 0, 0, True, SignalType.VOLKSWAGEN_MQB_MEB_CHECKSUM, volkswagen_mqb_meb_checksum)
+    elif dbc_name.startswith('vw_pq'):
+        return ChecksumState(8, 4, 0, -1, True, SignalType.XOR_CHECKSUM, xor_checksum)
+    elif dbc_name.startswith('subaru_global_'):
+        return ChecksumState(8, -1, 0, -1, True, SignalType.SUBARU_CHECKSUM, subaru_checksum)
+    elif dbc_name.startswith('chrysler_'):
+        return ChecksumState(8, -1, 7, -1, False, SignalType.CHRYSLER_CHECKSUM, chrysler_checksum)
+    elif dbc_name.startswith('fca_giorgio'):
+        return ChecksumState(8, -1, 7, -1, False, SignalType.FCA_GIORGIO_CHECKSUM, fca_giorgio_checksum)
+    elif dbc_name.startswith('comma_body'):
+        return ChecksumState(8, 4, 7, 3, False, SignalType.BODY_CHECKSUM, body_checksum)
+    elif dbc_name.startswith('tesla_model3_party'):
+        return ChecksumState(8, -1, 0, -1, True, SignalType.TESLA_CHECKSUM, tesla_checksum, tesla_setup_signal)
+    return None
+
+
+def set_signal_type(sig: Signal, chk: Optional[ChecksumState], dbc_name: str, line_num: int) -> None:
+    sig.calc_checksum = None
+    if chk:
+        if chk.setup_signal:
+            chk.setup_signal(sig, dbc_name, line_num)
+        if sig.name == 'CHECKSUM':
+            sig.type = chk.checksum_type
+            sig.calc_checksum = chk.calc_checksum
+        elif sig.name == 'COUNTER':
+            sig.type = SignalType.COUNTER
+
+
+# ***** packer *****
+class CANPacker:
+    def __init__(self, dbc_name: str):
+        dbc_path = dbc_name
+        if not os.path.exists(dbc_path):
+            dbc_path = os.path.join(os.path.dirname(__file__), '..', 'dbc', dbc_name + '.dbc')
+        if dbc_name in DBC_CACHE:
+            self.dbc = DBC_CACHE[dbc_name]
+        else:
+            self.dbc = parse_dbc(dbc_path)
+            DBC_CACHE[dbc_name] = self.dbc
+        self.counters: Dict[int, int] = {}
+
+    def pack(self, address: int, values: Dict[str, float]) -> bytearray:
+        msg = self.dbc.addr_to_msg.get(address)
+        if msg is None:
+            raise RuntimeError(f"undefined address {address}")
+        dat = bytearray(msg.size)
+        counter_set = False
+        for name, value in values.items():
+            sig = msg.sigs.get(name)
+            if sig is None:
+                continue
+            ival = int(round((value - sig.offset) / sig.factor))
+            if ival < 0:
+                ival = (1 << sig.size) + ival
+            set_value(dat, sig, ival)
+            if sig.type == SignalType.COUNTER or sig.name == 'COUNTER':
+                self.counters[address] = int(value)
+                counter_set = True
+        sig_counter = next((s for s in msg.sigs.values() if s.type == SignalType.COUNTER or s.name == 'COUNTER'), None)
+        if sig_counter and not counter_set:
+            if address not in self.counters:
+                self.counters[address] = 0
+            set_value(dat, sig_counter, self.counters[address])
+            self.counters[address] = (self.counters[address] + 1) % (1 << sig_counter.size)
+        sig_checksum = next((s for s in msg.sigs.values() if s.type > SignalType.COUNTER), None)
+        if sig_checksum and sig_checksum.calc_checksum:
+            checksum = sig_checksum.calc_checksum(address, sig_checksum, dat)
+            set_value(dat, sig_checksum, checksum)
+        return dat
+
+    def make_can_msg(self, name_or_addr, bus: int, values: Dict[str, float]):
+        if isinstance(name_or_addr, int):
+            addr = name_or_addr
+        else:
+            msg = self.dbc.name_to_msg.get(name_or_addr)
+            if msg is None:
+                raise RuntimeError(f"Undefined message {name_or_addr}")
+            addr = msg.address
+        dat = self.pack(addr, values)
+        return addr, bytes(dat), bus
+
+
+def set_value(msg: bytearray, sig: Signal, ival: int) -> None:
+    i = sig.lsb // 8
+    bits = sig.size
+    if sig.size < 64:
+        ival &= ((1 << sig.size) - 1)
+    while 0 <= i < len(msg) and bits > 0:
+        shift = sig.lsb % 8 if (sig.lsb // 8) == i else 0
+        size = min(bits, 8 - shift)
+        mask = ((1 << size) - 1) << shift
+        msg[i] &= ~mask
+        msg[i] |= (ival & ((1 << size) - 1)) << shift
+        bits -= size
+        ival >>= size
+        i = i + 1 if sig.is_little_endian else i - 1
+
---FILE---
@@ -1,8 +1,5 @@
 from opendbc.can.parser_pyx import CANParser, CANDefine
 assert CANParser, CANDefine
 
-try:
-  from opendbc.can.packer import CANPacker
-except Exception:  # fallback to compiled version if available
-  from opendbc.can.packer_pyx import CANPacker
+from opendbc.can.packer import CANPacker
 assert CANPacker
---FILE---
@@ -1,163 +1,160 @@
-# Python implementation of CANPacker
-from __future__ import annotations
+import re
 import os
-import math
 from dataclasses import dataclass
-from typing import Callable, Dict, Optional
+from collections.abc import Callable
 
-__all__ = ["CANPacker"]
-
-DBC_CACHE: Dict[str, "DBC"] = {}
+DBC_CACHE: dict[str, "DBC"] = {}
 
 
 class SignalType:
-    DEFAULT = 0
-    COUNTER = 1
-    HONDA_CHECKSUM = 2
-    TOYOTA_CHECKSUM = 3
-    BODY_CHECKSUM = 4
-    VOLKSWAGEN_MQB_MEB_CHECKSUM = 5
-    XOR_CHECKSUM = 6
-    SUBARU_CHECKSUM = 7
-    CHRYSLER_CHECKSUM = 8
-    HKG_CAN_FD_CHECKSUM = 9
-    FCA_GIORGIO_CHECKSUM = 10
-    TESLA_CHECKSUM = 11
+  DEFAULT = 0
+  COUNTER = 1
+  HONDA_CHECKSUM = 2
+  TOYOTA_CHECKSUM = 3
+  BODY_CHECKSUM = 4
+  VOLKSWAGEN_MQB_MEB_CHECKSUM = 5
+  XOR_CHECKSUM = 6
+  SUBARU_CHECKSUM = 7
+  CHRYSLER_CHECKSUM = 8
+  HKG_CAN_FD_CHECKSUM = 9
+  FCA_GIORGIO_CHECKSUM = 10
+  TESLA_CHECKSUM = 11
 
 
 @dataclass
 class Signal:
-    name: str
-    start_bit: int
-    msb: int
-    lsb: int
-    size: int
-    is_signed: bool
-    factor: float
-    offset: float
-    is_little_endian: bool
-    type: int = SignalType.DEFAULT
-    calc_checksum: Optional[Callable[[int, "Signal", bytearray], int]] = None
-
+  name: str
+  start_bit: int
+  msb: int
+  lsb: int
+  size: int
+  is_signed: bool
+  factor: float
+  offset: float
+  is_little_endian: bool
+  type: int = SignalType.DEFAULT
+  calc_checksum: 'Callable[[int, Signal, bytearray], int] | None' = None
 
 @dataclass
 class Msg:
-    name: str
-    address: int
-    size: int
-    sigs: Dict[str, Signal]
+  name: str
+  address: int
+  size: int
+  sigs: dict[str, Signal]
 
 
 @dataclass
 class DBC:
-    name: str
-    msgs: Dict[int, Msg]
-    addr_to_msg: Dict[int, Msg]
-    name_to_msg: Dict[str, Msg]
+  name: str
+  msgs: dict[int, Msg]
+  addr_to_msg: dict[int, Msg]
+  name_to_msg: dict[str, Msg]
 
 
 # ***** checksum functions *****
 
+
 def honda_checksum(address: int, sig: Signal, d: bytearray) -> int:
-    s = 0
-    extended = address > 0x7FF
-    addr = address
-    while addr:
-        s += addr & 0xF
-        addr >>= 4
-    for i in range(len(d)):
-        x = d[i]
-        if i == len(d) - 1:
-            x >>= 4
-        s += (x & 0xF) + (x >> 4)
-    s = 8 - s
-    if extended:
-        s += 3
-    return s & 0xF
+  s = 0
+  extended = address > 0x7FF
+  addr = address
+  while addr:
+    s += addr & 0xF
+    addr >>= 4
+  for i in range(len(d)):
+    x = d[i]
+    if i == len(d) - 1:
+      x >>= 4
+    s += (x & 0xF) + (x >> 4)
+  s = 8 - s
+  if extended:
+    s += 3
+  return s & 0xF
 
 
 def toyota_checksum(address: int, sig: Signal, d: bytearray) -> int:
-    s = len(d)
-    addr = address
-    while addr:
-        s += addr & 0xFF
-        addr >>= 8
-    for i in range(len(d) - 1):
-        s += d[i]
-    return s & 0xFF
+  s = len(d)
+  addr = address
+  while addr:
+    s += addr & 0xFF
+    addr >>= 8
+  for i in range(len(d) - 1):
+    s += d[i]
+  return s & 0xFF
 
 
 def subaru_checksum(address: int, sig: Signal, d: bytearray) -> int:
-    s = 0
-    addr = address
-    while addr:
-        s += addr & 0xFF
-        addr >>= 8
-    for i in range(1, len(d)):
-        s += d[i]
-    return s & 0xFF
+  s = 0
+  addr = address
+  while addr:
+    s += addr & 0xFF
+    addr >>= 8
+  for i in range(1, len(d)):
+    s += d[i]
+  return s & 0xFF
 
 
 def chrysler_checksum(address: int, sig: Signal, d: bytearray) -> int:
-    checksum = 0xFF
-    for j in range(len(d) - 1):
-        curr = d[j]
-        shift = 0x80
-        for _ in range(8):
-            bit_sum = curr & shift
-            temp_chk = checksum & 0x80
-            if bit_sum:
-                bit_sum = 0x1C
-                if temp_chk:
-                    bit_sum = 1
-                checksum = (checksum << 1) & 0xFF
-                temp_chk = checksum | 1
-                bit_sum ^= temp_chk
-            else:
-                if temp_chk:
-                    bit_sum = 0x1D
-                checksum = (checksum << 1) & 0xFF
-                bit_sum ^= checksum
-            checksum = bit_sum & 0xFF
-            shift >>= 1
-    return (~checksum) & 0xFF
+  checksum = 0xFF
+  for j in range(len(d) - 1):
+    curr = d[j]
+    shift = 0x80
+    for _ in range(8):
+      bit_sum = curr & shift
+      temp_chk = checksum & 0x80
+      if bit_sum:
+        bit_sum = 0x1C
+        if temp_chk:
+          bit_sum = 1
+        checksum = (checksum << 1) & 0xFF
+        temp_chk = checksum | 1
+        bit_sum ^= temp_chk
+      else:
+        if temp_chk:
+          bit_sum = 0x1D
+        checksum = (checksum << 1) & 0xFF
+        bit_sum ^= checksum
+      checksum = bit_sum & 0xFF
+      shift >>= 1
+  return (~checksum) & 0xFF
 
 
 def xor_checksum(address: int, sig: Signal, d: bytearray) -> int:
-    checksum = 0
-    checksum_byte = sig.start_bit // 8
-    for i in range(len(d)):
-        if i != checksum_byte:
-            checksum ^= d[i]
-    return checksum
+  checksum = 0
+  checksum_byte = sig.start_bit // 8
+  for i in range(len(d)):
+    if i != checksum_byte:
+      checksum ^= d[i]
+  return checksum
 
 
 def body_checksum(address: int, sig: Signal, d: bytearray) -> int:
-    crc = 0xFF
-    poly = 0xD5
-    for i in range(len(d) - 2, -1, -1):
-        crc ^= d[i]
-        for _ in range(8):
-            if crc & 0x80:
-                crc = ((crc << 1) ^ poly) & 0xFF
-            else:
-                crc = (crc << 1) & 0xFF
-    return crc
+  crc = 0xFF
+  poly = 0xD5
+  for i in range(len(d) - 2, -1, -1):
+    crc ^= d[i]
+    for _ in range(8):
+      if crc & 0x80:
+        crc = ((crc << 1) ^ poly) & 0xFF
+      else:
+        crc = (crc << 1) & 0xFF
+  return crc
 
 
 def volkswagen_mqb_meb_checksum(address: int, sig: Signal, d: bytearray) -> int:
-    crc = 0xFF
-    for i in range(1, len(d)):
-        crc ^= d[i]
-        crc = CRC8H2F[crc]
-    counter = d[1] & 0x0F
-    const = VOLKSWAGEN_MQB_MEB_CONSTANTS.get(address)
-    if const:
-        crc ^= const[counter]
-        crc = CRC8H2F[crc]
-    else:
-        pass
-    return crc ^ 0xFF
+  crc = 0xFF
+  for i in range(1, len(d)):
+    crc ^= d[i]
+    crc = CRC8H2F[crc]
+  counter = d[1] & 0x0F
+  const = VOLKSWAGEN_MQB_MEB_CONSTANTS.get(address)
+  if const:
+    crc ^= const[counter]
+    crc = CRC8H2F[crc]
+  else:
+    pass
+  return crc ^ 0xFF
+
 
 # crc lookup tables
 CRC8H2F = []
@@ -166,97 +163,97 @@ def volkswagen_mqb_meb_checksum(address: int, sig: Signal, d: bytearray) -> int:
 
 
 def _gen_crc8_table(poly: int) -> list[int]:
-    table = []
-    for i in range(256):
-        crc = i
-        for _ in range(8):
-            if crc & 0x80:
-                crc = ((crc << 1) ^ poly) & 0xFF
-            else:
-                crc = (crc << 1) & 0xFF
-        table.append(crc)
-    return table
+  table = []
+  for i in range(256):
+    crc = i
+    for _ in range(8):
+      if crc & 0x80:
+        crc = ((crc << 1) ^ poly) & 0xFF
+      else:
+        crc = (crc << 1) & 0xFF
+    table.append(crc)
+  return table
 
 
 def _gen_crc16_table(poly: int) -> list[int]:
-    table = []
-    for i in range(256):
-        crc = i << 8
-        for _ in range(8):
-            if crc & 0x8000:
-                crc = ((crc << 1) ^ poly) & 0xFFFF
-            else:
-                crc = (crc << 1) & 0xFFFF
-        table.append(crc)
-    return table
+  table = []
+  for i in range(256):
+    crc = i << 8
+    for _ in range(8):
+      if crc & 0x8000:
+        crc = ((crc << 1) ^ poly) & 0xFFFF
+      else:
+        crc = (crc << 1) & 0xFFFF
+    table.append(crc)
+  return table
 
 
 CRC8H2F = _gen_crc8_table(0x2F)
 CRC8J1850 = _gen_crc8_table(0x1D)
 CRC16_XMODEM = _gen_crc16_table(0x1021)
 
-VOLKSWAGEN_MQB_MEB_CONSTANTS: Dict[int, list[int]] = {
-    0x40:  [0x40]*16,
-    0x86:  [0x86]*16,
-    0x9F:  [0xF5]*16,
-    0xAD:  [0x3F,0x69,0x39,0xDC,0x94,0xF9,0x14,0x64,0xD8,0x6A,0x34,0xCE,0xA2,0x55,0xB5,0x2C],
-    0x0DB: [0x09,0xFA,0xCA,0x8E,0x62,0xD5,0xD1,0xF0,0x31,0xA0,0xAF,0xDA,0x4D,0x1A,0x0A,0x97],
-    0xFC:  [0x77,0x5C,0xA0,0x89,0x4B,0x7C,0xBB,0xD6,0x1F,0x6C,0x4F,0xF6,0x20,0x2B,0x43,0xDD],
-    0xFD:  [0xB4,0xEF,0xF8,0x49,0x1E,0xE5,0xC2,0xC0,0x97,0x19,0x3C,0xC9,0xF1,0x98,0xD6,0x61],
-    0x101: [0xAA]*16,
-    0x102: [0xD7,0x12,0x85,0x7E,0x0B,0x34,0xFA,0x16,0x7A,0x25,0x2D,0x8F,0x04,0x8E,0x5D,0x35],
-    0x106: [0x07]*16,
-    0x10B: [0x77,0x5C,0xA0,0x89,0x4B,0x7C,0xBB,0xD6,0x1F,0x6C,0x4F,0xF6,0x20,0x2B,0x43,0xDD],
+VOLKSWAGEN_MQB_MEB_CONSTANTS: dict[int, list[int]] = {
+  0x40: [0x40] * 16,
+  0x86: [0x86] * 16,
+  0x9F: [0xF5] * 16,
+  0xAD: [0x3F, 0x69, 0x39, 0xDC, 0x94, 0xF9, 0x14, 0x64, 0xD8, 0x6A, 0x34, 0xCE, 0xA2, 0x55, 0xB5, 0x2C],
+  0x0DB: [0x09, 0xFA, 0xCA, 0x8E, 0x62, 0xD5, 0xD1, 0xF0, 0x31, 0xA0, 0xAF, 0xDA, 0x4D, 0x1A, 0x0A, 0x97],
+  0xFC: [0x77, 0x5C, 0xA0, 0x89, 0x4B, 0x7C, 0xBB, 0xD6, 0x1F, 0x6C, 0x4F, 0xF6, 0x20, 0x2B, 0x43, 0xDD],
+  0xFD: [0xB4, 0xEF, 0xF8, 0x49, 0x1E, 0xE5, 0xC2, 0xC0, 0x97, 0x19, 0x3C, 0xC9, 0xF1, 0x98, 0xD6, 0x61],
+  0x101: [0xAA] * 16,
+  0x102: [0xD7, 0x12, 0x85, 0x7E, 0x0B, 0x34, 0xFA, 0x16, 0x7A, 0x25, 0x2D, 0x8F, 0x04, 0x8E, 0x5D, 0x35],
+  0x106: [0x07] * 16,
+  0x10B: [0x77, 0x5C, 0xA0, 0x89, 0x4B, 0x7C, 0xBB, 0xD6, 0x1F, 0x6C, 0x4F, 0xF6, 0x20, 0x2B, 0x43, 0xDD],
 }
 
 
 def hkg_can_fd_checksum(address: int, sig: Signal, d: bytearray) -> int:
-    crc = 0
-    for i in range(2, len(d)):
-        crc = ((crc << 8) ^ CRC16_XMODEM[(crc >> 8) ^ d[i]]) & 0xFFFF
-    crc = ((crc << 8) ^ CRC16_XMODEM[(crc >> 8) ^ ((address >> 0) & 0xFF)]) & 0xFFFF
-    crc = ((crc << 8) ^ CRC16_XMODEM[(crc >> 8) ^ ((address >> 8) & 0xFF)]) & 0xFFFF
-    if len(d) == 8:
-        crc ^= 0x5F29
-    elif len(d) == 16:
-        crc ^= 0x041D
-    elif len(d) == 24:
-        crc ^= 0x819D
-    elif len(d) == 32:
-        crc ^= 0x9F5B
-    return crc
+  crc = 0
+  for i in range(2, len(d)):
+    crc = ((crc << 8) ^ CRC16_XMODEM[(crc >> 8) ^ d[i]]) & 0xFFFF
+  crc = ((crc << 8) ^ CRC16_XMODEM[(crc >> 8) ^ ((address >> 0) & 0xFF)]) & 0xFFFF
+  crc = ((crc << 8) ^ CRC16_XMODEM[(crc >> 8) ^ ((address >> 8) & 0xFF)]) & 0xFFFF
+  if len(d) == 8:
+    crc ^= 0x5F29
+  elif len(d) == 16:
+    crc ^= 0x041D
+  elif len(d) == 24:
+    crc ^= 0x819D
+  elif len(d) == 32:
+    crc ^= 0x9F5B
+  return crc
 
 
 def fca_giorgio_checksum(address: int, sig: Signal, d: bytearray) -> int:
-    crc = 0
-    for i in range(len(d) - 1):
-        crc ^= d[i]
-        crc = CRC8J1850[crc]
-    if address == 0xDE:
-        return crc ^ 0x10
-    elif address == 0x106:
-        return crc ^ 0xF6
-    elif address == 0x122:
-        return crc ^ 0xF1
-    else:
-        return crc ^ 0x0A
+  crc = 0
+  for i in range(len(d) - 1):
+    crc ^= d[i]
+    crc = CRC8J1850[crc]
+  if address == 0xDE:
+    return crc ^ 0x10
+  elif address == 0x106:
+    return crc ^ 0xF6
+  elif address == 0x122:
+    return crc ^ 0xF1
+  else:
+    return crc ^ 0x0A
 
 
 def tesla_checksum(address: int, sig: Signal, d: bytearray) -> int:
-    checksum = (address & 0xFF) + ((address >> 8) & 0xFF)
-    checksum_byte = sig.start_bit // 8
-    for i in range(len(d)):
-        if i != checksum_byte:
-            checksum += d[i]
-    return checksum & 0xFF
+  checksum = (address & 0xFF) + ((address >> 8) & 0xFF)
+  checksum_byte = sig.start_bit // 8
+  for i in range(len(d)):
+    if i != checksum_byte:
+      checksum += d[i]
+  return checksum & 0xFF
 
 
 def tesla_setup_signal(sig: Signal, dbc_name: str, line_num: int) -> None:
-    if sig.name.endswith("Counter"):
-        sig.type = SignalType.COUNTER
-    elif sig.name.endswith("Checksum"):
-        sig.type = SignalType.TESLA_CHECKSUM
-        sig.calc_checksum = tesla_checksum
+  if sig.name.endswith("Counter"):
+    sig.type = SignalType.COUNTER
+  elif sig.name.endswith("Checksum"):
+    sig.type = SignalType.TESLA_CHECKSUM
+    sig.calc_checksum = tesla_checksum
 
 
 # ***** DBC parser *****
@@ -266,178 +263,177 @@ def tesla_setup_signal(sig: Signal, dbc_name: str, line_num: int) -> None:
 
 
 def parse_dbc(path: str) -> DBC:
-    name = os.path.basename(path).replace('.dbc', '')
-    with open(path) as f:
-        lines = f.readlines()
-
-    checksum_state = get_checksum_state(name)
-    be_bits = [j + i * 8 for i in range(64) for j in range(7, -1, -1)]
-    msgs: Dict[int, Msg] = {}
-    addr_to_msg: Dict[int, Msg] = {}
-    name_to_msg: Dict[str, Msg] = {}
-    address = 0
-    signals_temp: Dict[int, Dict[str, Signal]] = {}
-    for line_num, line in enumerate(lines, 1):
-        line = line.strip()
-        if line.startswith('BO_ '):
-            m = BO_RE.match(line)
-            if not m:
-                continue
-            address = int(m.group(1), 0)
-            msg_name = m.group(2)
-            size = int(m.group(3), 0)
-            sigs = {}
-            msgs[address] = Msg(msg_name, address, size, sigs)
-            addr_to_msg[address] = msgs[address]
-            name_to_msg[msg_name] = msgs[address]
-            signals_temp[address] = sigs
-        elif line.startswith('SG_ '):
-            m = SG_RE.search(line)
-            offset = 0
-            if not m:
-                m = SGM_RE.search(line)
-                if not m:
-                    continue
-                offset = 1
-            sig_name = m.group(1)
-            start_bit = int(m.group(2+offset))
-            size = int(m.group(3+offset))
-            is_little_endian = m.group(4+offset) == '1'
-            is_signed = m.group(5+offset) == '-'
-            factor = float(m.group(6+offset))
-            offset_val = float(m.group(7+offset))
-
-            if is_little_endian:
-                lsb = start_bit
-                msb = start_bit + size - 1
-            else:
-                idx = be_bits.index(start_bit)
-                lsb = be_bits[idx + size - 1]
-                msb = start_bit
-
-            sig = Signal(sig_name, start_bit, msb, lsb, size, is_signed, factor, offset_val, is_little_endian)
-            set_signal_type(sig, checksum_state, name, line_num)
-            signals_temp[address][sig_name] = sig
-    for addr, sigs in signals_temp.items():
-        msgs[addr].sigs = sigs
-    dbc = DBC(name, msgs, addr_to_msg, name_to_msg)
-    return dbc
+  name = os.path.basename(path).replace(".dbc", "")
+  with open(path) as f:
+    lines = f.readlines()
+
+  checksum_state = get_checksum_state(name)
+  be_bits = [j + i * 8 for i in range(64) for j in range(7, -1, -1)]
+  msgs: dict[int, Msg] = {}
+  addr_to_msg: dict[int, Msg] = {}
+  name_to_msg: dict[str, Msg] = {}
+  address = 0
+  signals_temp: dict[int, dict[str, Signal]] = {}
+  for line_num, line in enumerate(lines, 1):
+    line = line.strip()
+    if line.startswith("BO_ "):
+      m = BO_RE.match(line)
+      if not m:
+        continue
+      address = int(m.group(1), 0)
+      msg_name = m.group(2)
+      size = int(m.group(3), 0)
+      sigs = {}
+      msgs[address] = Msg(msg_name, address, size, sigs)
+      addr_to_msg[address] = msgs[address]
+      name_to_msg[msg_name] = msgs[address]
+      signals_temp[address] = sigs
+    elif line.startswith("SG_ "):
+      m = SG_RE.search(line)
+      offset = 0
+      if not m:
+        m = SGM_RE.search(line)
+        if not m:
+          continue
+        offset = 1
+      sig_name = m.group(1)
+      start_bit = int(m.group(2 + offset))
+      size = int(m.group(3 + offset))
+      is_little_endian = m.group(4 + offset) == "1"
+      is_signed = m.group(5 + offset) == "-"
+      factor = float(m.group(6 + offset))
+      offset_val = float(m.group(7 + offset))
+
+      if is_little_endian:
+        lsb = start_bit
+        msb = start_bit + size - 1
+      else:
+        idx = be_bits.index(start_bit)
+        lsb = be_bits[idx + size - 1]
+        msb = start_bit
+
+      sig = Signal(sig_name, start_bit, msb, lsb, size, is_signed, factor, offset_val, is_little_endian)
+      set_signal_type(sig, checksum_state, name, line_num)
+      signals_temp[address][sig_name] = sig
+  for addr, sigs in signals_temp.items():
+    msgs[addr].sigs = sigs
+  dbc = DBC(name, msgs, addr_to_msg, name_to_msg)
+  return dbc
 
 
 @dataclass
 class ChecksumState:
-    checksum_size: int
-    counter_size: int
-    checksum_start_bit: int
-    counter_start_bit: int
-    little_endian: bool
-    checksum_type: int
-    calc_checksum: Optional[Callable[[int, Signal, bytearray], int]]
-    setup_signal: Optional[Callable[[Signal, str, int], None]] = None
-
-
-def get_checksum_state(dbc_name: str) -> Optional[ChecksumState]:
-    if dbc_name.startswith(('honda_', 'acura_')):
-        return ChecksumState(4, 2, 3, 5, False, SignalType.HONDA_CHECKSUM, honda_checksum)
-    elif dbc_name.startswith(('toyota_', 'lexus_')):
-        return ChecksumState(8, -1, 7, -1, False, SignalType.TOYOTA_CHECKSUM, toyota_checksum)
-    elif dbc_name.startswith('hyundai_canfd_generated'):
-        return ChecksumState(16, -1, 0, -1, True, SignalType.HKG_CAN_FD_CHECKSUM, hkg_can_fd_checksum)
-    elif dbc_name.startswith(('vw_mqb', 'vw_mqbevo', 'vw_meb')):
-        return ChecksumState(8, 4, 0, 0, True, SignalType.VOLKSWAGEN_MQB_MEB_CHECKSUM, volkswagen_mqb_meb_checksum)
-    elif dbc_name.startswith('vw_pq'):
-        return ChecksumState(8, 4, 0, -1, True, SignalType.XOR_CHECKSUM, xor_checksum)
-    elif dbc_name.startswith('subaru_global_'):
-        return ChecksumState(8, -1, 0, -1, True, SignalType.SUBARU_CHECKSUM, subaru_checksum)
-    elif dbc_name.startswith('chrysler_'):
-        return ChecksumState(8, -1, 7, -1, False, SignalType.CHRYSLER_CHECKSUM, chrysler_checksum)
-    elif dbc_name.startswith('fca_giorgio'):
-        return ChecksumState(8, -1, 7, -1, False, SignalType.FCA_GIORGIO_CHECKSUM, fca_giorgio_checksum)
-    elif dbc_name.startswith('comma_body'):
-        return ChecksumState(8, 4, 7, 3, False, SignalType.BODY_CHECKSUM, body_checksum)
-    elif dbc_name.startswith('tesla_model3_party'):
-        return ChecksumState(8, -1, 0, -1, True, SignalType.TESLA_CHECKSUM, tesla_checksum, tesla_setup_signal)
-    return None
-
-
-def set_signal_type(sig: Signal, chk: Optional[ChecksumState], dbc_name: str, line_num: int) -> None:
-    sig.calc_checksum = None
-    if chk:
-        if chk.setup_signal:
-            chk.setup_signal(sig, dbc_name, line_num)
-        if sig.name == 'CHECKSUM':
-            sig.type = chk.checksum_type
-            sig.calc_checksum = chk.calc_checksum
-        elif sig.name == 'COUNTER':
-            sig.type = SignalType.COUNTER
+  checksum_size: int
+  counter_size: int
+  checksum_start_bit: int
+  counter_start_bit: int
+  little_endian: bool
+  checksum_type: int
+  calc_checksum: Callable[[int, Signal, bytearray], int] | None
+  setup_signal: Callable[[Signal, str, int], None] | None = None
+
+
+def get_checksum_state(dbc_name: str) -> ChecksumState | None:
+  if dbc_name.startswith(("honda_", "acura_")):
+    return ChecksumState(4, 2, 3, 5, False, SignalType.HONDA_CHECKSUM, honda_checksum)
+  elif dbc_name.startswith(("toyota_", "lexus_")):
+    return ChecksumState(8, -1, 7, -1, False, SignalType.TOYOTA_CHECKSUM, toyota_checksum)
+  elif dbc_name.startswith("hyundai_canfd_generated"):
+    return ChecksumState(16, -1, 0, -1, True, SignalType.HKG_CAN_FD_CHECKSUM, hkg_can_fd_checksum)
+  elif dbc_name.startswith(("vw_mqb", "vw_mqbevo", "vw_meb")):
+    return ChecksumState(8, 4, 0, 0, True, SignalType.VOLKSWAGEN_MQB_MEB_CHECKSUM, volkswagen_mqb_meb_checksum)
+  elif dbc_name.startswith("vw_pq"):
+    return ChecksumState(8, 4, 0, -1, True, SignalType.XOR_CHECKSUM, xor_checksum)
+  elif dbc_name.startswith("subaru_global_"):
+    return ChecksumState(8, -1, 0, -1, True, SignalType.SUBARU_CHECKSUM, subaru_checksum)
+  elif dbc_name.startswith("chrysler_"):
+    return ChecksumState(8, -1, 7, -1, False, SignalType.CHRYSLER_CHECKSUM, chrysler_checksum)
+  elif dbc_name.startswith("fca_giorgio"):
+    return ChecksumState(8, -1, 7, -1, False, SignalType.FCA_GIORGIO_CHECKSUM, fca_giorgio_checksum)
+  elif dbc_name.startswith("comma_body"):
+    return ChecksumState(8, 4, 7, 3, False, SignalType.BODY_CHECKSUM, body_checksum)
+  elif dbc_name.startswith("tesla_model3_party"):
+    return ChecksumState(8, -1, 0, -1, True, SignalType.TESLA_CHECKSUM, tesla_checksum, tesla_setup_signal)
+  return None
+
+
+def set_signal_type(sig: Signal, chk: ChecksumState | None, dbc_name: str, line_num: int) -> None:
+  sig.calc_checksum = None
+  if chk:
+    if chk.setup_signal:
+      chk.setup_signal(sig, dbc_name, line_num)
+    if sig.name == "CHECKSUM":
+      sig.type = chk.checksum_type
+      sig.calc_checksum = chk.calc_checksum
+    elif sig.name == "COUNTER":
+      sig.type = SignalType.COUNTER
 
 
 # ***** packer *****
 class CANPacker:
-    def __init__(self, dbc_name: str):
-        dbc_path = dbc_name
-        if not os.path.exists(dbc_path):
-            dbc_path = os.path.join(os.path.dirname(__file__), '..', 'dbc', dbc_name + '.dbc')
-        if dbc_name in DBC_CACHE:
-            self.dbc = DBC_CACHE[dbc_name]
-        else:
-            self.dbc = parse_dbc(dbc_path)
-            DBC_CACHE[dbc_name] = self.dbc
-        self.counters: Dict[int, int] = {}
-
-    def pack(self, address: int, values: Dict[str, float]) -> bytearray:
-        msg = self.dbc.addr_to_msg.get(address)
-        if msg is None:
-            raise RuntimeError(f"undefined address {address}")
-        dat = bytearray(msg.size)
-        counter_set = False
-        for name, value in values.items():
-            sig = msg.sigs.get(name)
-            if sig is None:
-                continue
-            ival = int(round((value - sig.offset) / sig.factor))
-            if ival < 0:
-                ival = (1 << sig.size) + ival
-            set_value(dat, sig, ival)
-            if sig.type == SignalType.COUNTER or sig.name == 'COUNTER':
-                self.counters[address] = int(value)
-                counter_set = True
-        sig_counter = next((s for s in msg.sigs.values() if s.type == SignalType.COUNTER or s.name == 'COUNTER'), None)
-        if sig_counter and not counter_set:
-            if address not in self.counters:
-                self.counters[address] = 0
-            set_value(dat, sig_counter, self.counters[address])
-            self.counters[address] = (self.counters[address] + 1) % (1 << sig_counter.size)
-        sig_checksum = next((s for s in msg.sigs.values() if s.type > SignalType.COUNTER), None)
-        if sig_checksum and sig_checksum.calc_checksum:
-            checksum = sig_checksum.calc_checksum(address, sig_checksum, dat)
-            set_value(dat, sig_checksum, checksum)
-        return dat
-
-    def make_can_msg(self, name_or_addr, bus: int, values: Dict[str, float]):
-        if isinstance(name_or_addr, int):
-            addr = name_or_addr
-        else:
-            msg = self.dbc.name_to_msg.get(name_or_addr)
-            if msg is None:
-                raise RuntimeError(f"Undefined message {name_or_addr}")
-            addr = msg.address
-        dat = self.pack(addr, values)
-        return addr, bytes(dat), bus
+  def __init__(self, dbc_name: str):
+    dbc_path = dbc_name
+    if not os.path.exists(dbc_path):
+      dbc_path = os.path.join(os.path.dirname(__file__), "..", "dbc", dbc_name + ".dbc")
+    if dbc_name in DBC_CACHE:
+      self.dbc = DBC_CACHE[dbc_name]
+    else:
+      self.dbc = parse_dbc(dbc_path)
+      DBC_CACHE[dbc_name] = self.dbc
+    self.counters: dict[int, int] = {}
+
+  def pack(self, address: int, values: dict[str, float]) -> bytearray:
+    msg = self.dbc.addr_to_msg.get(address)
+    if msg is None:
+      raise RuntimeError(f"undefined address {address}")
+    dat = bytearray(msg.size)
+    counter_set = False
+    for name, value in values.items():
+      sig = msg.sigs.get(name)
+      if sig is None:
+        continue
+      ival = int(round((value - sig.offset) / sig.factor))
+      if ival < 0:
+        ival = (1 << sig.size) + ival
+      set_value(dat, sig, ival)
+      if sig.type == SignalType.COUNTER or sig.name == "COUNTER":
+        self.counters[address] = int(value)
+        counter_set = True
+    sig_counter = next((s for s in msg.sigs.values() if s.type == SignalType.COUNTER or s.name == "COUNTER"), None)
+    if sig_counter and not counter_set:
+      if address not in self.counters:
+        self.counters[address] = 0
+      set_value(dat, sig_counter, self.counters[address])
+      self.counters[address] = (self.counters[address] + 1) % (1 << sig_counter.size)
+    sig_checksum = next((s for s in msg.sigs.values() if s.type > SignalType.COUNTER), None)
+    if sig_checksum and sig_checksum.calc_checksum:
+      checksum = sig_checksum.calc_checksum(address, sig_checksum, dat)
+      set_value(dat, sig_checksum, checksum)
+    return dat
+
+  def make_can_msg(self, name_or_addr, bus: int, values: dict[str, float]):
+    if isinstance(name_or_addr, int):
+      addr = name_or_addr
+    else:
+      msg = self.dbc.name_to_msg.get(name_or_addr)
+      if msg is None:
+        raise RuntimeError(f"Undefined message {name_or_addr}")
+      addr = msg.address
+    dat = self.pack(addr, values)
+    return addr, bytes(dat), bus
 
 
 def set_value(msg: bytearray, sig: Signal, ival: int) -> None:
-    i = sig.lsb // 8
-    bits = sig.size
-    if sig.size < 64:
-        ival &= ((1 << sig.size) - 1)
-    while 0 <= i < len(msg) and bits > 0:
-        shift = sig.lsb % 8 if (sig.lsb // 8) == i else 0
-        size = min(bits, 8 - shift)
-        mask = ((1 << size) - 1) << shift
-        msg[i] &= ~mask
-        msg[i] |= (ival & ((1 << size) - 1)) << shift
-        bits -= size
-        ival >>= size
-        i = i + 1 if sig.is_little_endian else i - 1
-
+  i = sig.lsb // 8
+  bits = sig.size
+  if sig.size < 64:
+    ival &= (1 << sig.size) - 1
+  while 0 <= i < len(msg) and bits > 0:
+    shift = sig.lsb % 8 if (sig.lsb // 8) == i else 0
+    size = min(bits, 8 - shift)
+    mask = ((1 << size) - 1) << shift
+    msg[i] &= ~mask
+    msg[i] |= (ival & ((1 << size) - 1)) << shift
+    bits -= size
+    ival >>= size
+    i = i + 1 if sig.is_little_endian else i - 1
---FILE---
@@ -258,8 +258,8 @@ def tesla_setup_signal(sig: Signal, dbc_name: str, line_num: int) -> None:
 
 # ***** DBC parser *****
 BO_RE = re.compile(r"^BO_ (\w+) (\w+) *: (\w+) (\w+)")
-SG_RE = re.compile(r"^SG_ (\w+) : (\d+)\|(\d+)@(\d)([+-]) \(([0-9.+\-eE]+),([0-9.+\-eE]+)\) \([0-9.+\-eE]+\|[0-9.+\-eE]+\) \".*\" .*")
-SGM_RE = re.compile(r"^SG_ (\w+) (\w+) *: (\d+)\|(\d+)@(\d)([+-]) \(([0-9.+\-eE]+),([0-9.+\-eE]+)\) \([0-9.+\-eE]+\|[0-9.+\-eE]+\) \".*\" .*")
+SG_RE = re.compile(r"^SG_ (\w+) : (\d+)\|(\d+)@(\d)([+-]) \(([0-9.+\-eE]+),([0-9.+\-eE]+)\) \[[0-9.+\-eE]+\|[0-9.+\-eE]+\] \".*\" .*")
+SGM_RE = re.compile(r"^SG_ (\w+) (\w+) *: (\d+)\|(\d+)@(\d)([+-]) \(([0-9.+\-eE]+),([0-9.+\-eE]+)\) \[[0-9.+\-eE]+\|[0-9.+\-eE]+\] \".*\" .*")
 
 
 def parse_dbc(path: str) -> DBC:
@@ -378,14 +378,17 @@ def __init__(self, dbc_name: str):
     if dbc_name in DBC_CACHE:
       self.dbc = DBC_CACHE[dbc_name]
     else:
-      self.dbc = parse_dbc(dbc_path)
-      DBC_CACHE[dbc_name] = self.dbc
+      try:
+        self.dbc = parse_dbc(dbc_path)
+        DBC_CACHE[dbc_name] = self.dbc
+      except FileNotFoundError as e:
+        raise RuntimeError(f"DBC file not found: {dbc_path}") from e
     self.counters: dict[int, int] = {}
 
   def pack(self, address: int, values: dict[str, float]) -> bytearray:
     msg = self.dbc.addr_to_msg.get(address)
     if msg is None:
-      raise RuntimeError(f"undefined address {address}")
+      return bytearray()
     dat = bytearray(msg.size)
     counter_set = False
     for name, value in values.items():
@@ -417,9 +420,11 @@ def make_can_msg(self, name_or_addr, bus: int, values: dict[str, float]):
     else:
       msg = self.dbc.name_to_msg.get(name_or_addr)
       if msg is None:
-        raise RuntimeError(f"Undefined message {name_or_addr}")
+        return 0, b'', bus
       addr = msg.address
     dat = self.pack(addr, values)
+    if len(dat) == 0:
+      return 0, b'', bus
     return addr, bytes(dat), bus
 
 
---FILE---
@@ -372,6 +372,9 @@ def set_signal_type(sig: Signal, chk: ChecksumState | None, dbc_name: str, line_
 # ***** packer *****
 class CANPacker:
   def __init__(self, dbc_name: str):
+    # Handle both string and bytes input (for compatibility with CANParser.dbc_name)
+    if isinstance(dbc_name, bytes):
+      dbc_name = dbc_name.decode("utf-8")
     dbc_path = dbc_name
     if not os.path.exists(dbc_path):
       dbc_path = os.path.join(os.path.dirname(__file__), "..", "dbc", dbc_name + ".dbc")
---FILE---
@@ -3,21 +3,20 @@ Import('env', 'envCython', 'common', 'arch')
 envDBC = env.Clone()
 dbc_file_path = '-DDBC_FILE_PATH=\'"%s"\'' % (envDBC.Dir("../dbc").abspath)
 envDBC['CXXFLAGS'] += [dbc_file_path]
-src = ["dbc.cc", "parser.cc", "packer.cc", "car_specific.cc"]
+src = ["dbc.cc", "parser.cc", "car_specific.cc"]
 
 # shared library for openpilot
 LINKFLAGS = envDBC["LINKFLAGS"]
 if arch == "Darwin":
   LINKFLAGS += ["-Wl,-install_name,@loader_path/libdbc.dylib"]
 libdbc = envDBC.SharedLibrary('libdbc', src, LIBS=[common, ], LINKFLAGS=LINKFLAGS)
 
-# Build packer and parser
+# Build parser
 lenv = envCython.Clone()
 lenv["LIBPATH"].append(Dir("."))
 lenv["RPATH"] = [lenv.Literal('\\$$ORIGIN')]
 parser = lenv.Program('parser_pyx.so', 'parser_pyx.pyx', LIBS=[common, libdbc[0].name])
-packer = lenv.Program('packer_pyx.so', 'packer_pyx.pyx', LIBS=[common, libdbc[0].name])
 
-opendbc_python = Alias("opendbc_python", [parser, packer])
+opendbc_python = Alias("opendbc_python", [parser, ])
 
 Export('opendbc_python')
---FILE---
@@ -108,15 +108,3 @@ class CANParser {
   void UpdateCans(const CanData &can, std::set<uint32_t> &updated_addresses);
   void UpdateValid(uint64_t nanos);
 };
-
-class CANPacker {
-private:
-  const DBC *dbc = NULL;
-  std::unordered_map<uint32_t, std::unordered_map<std::string, Signal>> signal_lookup;
-  std::map<uint32_t, uint32_t> counters;
-
-public:
-  CANPacker(const std::string& dbc_name);
-  std::vector<uint8_t> pack(uint32_t address, const std::vector<SignalPackValue> &values);
-  const Msg* lookup_message(uint32_t address);
-};
---FILE---
@@ -1,109 +0,0 @@
-#include <algorithm>
-#include <cassert>
-#include <cmath>
-#include <map>
-#include <stdexcept>
-#include <string>
-#include <utility>
-#include <vector>
-
-#include "opendbc/can/common.h"
-
-
-void set_value(std::vector<uint8_t> &msg, const Signal &sig, int64_t ival) {
-  int i = sig.lsb / 8;
-  int bits = sig.size;
-  if (sig.size < 64) {
-    ival &= ((1ULL << sig.size) - 1);
-  }
-
-  while (i >= 0 && i < msg.size() && bits > 0) {
-    int shift = (int)(sig.lsb / 8) == i ? sig.lsb % 8 : 0;
-    int size = std::min(bits, 8 - shift);
-
-    msg[i] &= ~(((1ULL << size) - 1) << shift);
-    msg[i] |= (ival & ((1ULL << size) - 1)) << shift;
-
-    bits -= size;
-    ival >>= size;
-    i = sig.is_little_endian ? i+1 : i-1;
-  }
-}
-
-CANPacker::CANPacker(const std::string& dbc_name) {
-  dbc = dbc_lookup(dbc_name);
-  assert(dbc);
-
-  for (const auto& msg : dbc->msgs) {
-    for (const auto& sig : msg.sigs) {
-      signal_lookup[msg.address][sig.name] = sig;
-    }
-  }
-}
-
-std::vector<uint8_t> CANPacker::pack(uint32_t address, const std::vector<SignalPackValue> &signals) {
-  auto msg_it = dbc->addr_to_msg.find(address);
-  if (msg_it == dbc->addr_to_msg.end()) {
-    LOGE("undefined address %d", address);
-    return {};
-  }
-
-  std::vector<uint8_t> ret(msg_it->second->size, 0);
-
-  // set all values for all given signal/value pairs
-  bool counter_set = false;
-  for (const auto& sigval : signals) {
-    auto sig_it = signal_lookup[address].find(sigval.name);
-    if (sig_it == signal_lookup[address].end()) {
-      // TODO: do something more here. invalid flag like CANParser?
-      LOGE("undefined signal %s - %d\n", sigval.name.c_str(), address);
-      continue;
-    }
-    const auto &sig = sig_it->second;
-
-    int64_t ival = (int64_t)(round((sigval.value - sig.offset) / sig.factor));
-    if (ival < 0) {
-      ival = (1ULL << sig.size) + ival;
-    }
-    set_value(ret, sig, ival);
-
-    // FIXME: Type is only assigned if DBC has a ChecksumState
-    if (sig.type == COUNTER || sig.name == "COUNTER") {
-      counters[address] = sigval.value;
-      counter_set = true;
-    }
-  }
-
-  // set message counter
-  auto sig_it_counter = std::find_if(signal_lookup[address].begin(), signal_lookup[address].end(), [](const auto& pair) {
-    return pair.second.type == COUNTER || pair.first == "COUNTER";
-  });
-  if (!counter_set && sig_it_counter != signal_lookup[address].end()) {
-    const auto& sig = sig_it_counter->second;
-
-    if (counters.find(address) == counters.end()) {
-      counters[address] = 0;
-    }
-    set_value(ret, sig, counters[address]);
-    counters[address] = (counters[address] + 1) % (1 << sig.size);
-  }
-
-  // set message checksum
-  auto sig_it_checksum = std::find_if(signal_lookup[address].begin(), signal_lookup[address].end(), [](const auto& pair) {
-    return pair.second.type > COUNTER;
-  });
-  if (sig_it_checksum != signal_lookup[address].end()) {
-    const auto &sig = sig_it_checksum->second;
-    if (sig.calc_checksum != nullptr) {
-      unsigned int checksum = sig.calc_checksum(address, sig, ret);
-      set_value(ret, sig, checksum);
-    }
-  }
-
-  return ret;
-}
-
-// This function has a definition in common.h and is used in PlotJuggler
-const Msg* CANPacker::lookup_message(uint32_t address) {
-  return dbc->addr_to_msg.at(address);
-}
---FILE---
@@ -1,5 +1,6 @@
 import re
 import os
+import math
 from dataclasses import dataclass
 from collections.abc import Callable
 
@@ -398,7 +399,7 @@ def pack(self, address: int, values: dict[str, float]) -> bytearray:
       sig = msg.sigs.get(name)
       if sig is None:
         continue
-      ival = int(round((value - sig.offset) / sig.factor))
+      ival = int(math.floor((value - sig.offset) / sig.factor + 0.5))
       if ival < 0:
         ival = (1 << sig.size) + ival
       set_value(dat, sig, ival)
---FILE---
@@ -1,68 +0,0 @@
-# distutils: language = c++
-# cython: c_string_encoding=ascii, language_level=3
-
-from libc.stdint cimport uint8_t, uint32_t
-from libcpp.string cimport string
-from libcpp.vector cimport vector
-
-from .common cimport CANPacker as cpp_CANPacker
-from .common cimport dbc_lookup, SignalPackValue, DBC, Msg
-
-
-cdef class CANPacker:
-  cdef:
-    cpp_CANPacker *packer
-    const DBC *dbc
-
-  def __init__(self, dbc_name):
-    self.dbc = dbc_lookup(dbc_name)
-    if not self.dbc:
-      raise RuntimeError(f"Can't lookup {dbc_name}")
-
-    cdef string cpp_dbc_name
-    if isinstance(dbc_name, str):
-      cpp_dbc_name = dbc_name.encode("utf-8")
-    else:
-      cpp_dbc_name = dbc_name
-    with nogil:
-      self.packer = new cpp_CANPacker(cpp_dbc_name)
-
-  def __dealloc__(self):
-    if self.packer:
-      with nogil:
-        del self.packer
-
-  cdef vector[uint8_t] pack(self, addr, values):
-    cdef vector[SignalPackValue] values_thing
-    cdef uint32_t value_len = len(values)
-    with nogil:
-      values_thing.reserve(value_len)
-
-    cdef SignalPackValue spv
-    for name, value in values.iteritems():
-      spv.name = name.encode("utf8")
-      spv.value = value
-      with nogil:
-        values_thing.push_back(spv)
-
-    cdef vector[uint8_t] result
-    cdef uint32_t addr_cpp = addr
-    with nogil:
-      result = self.packer.pack(addr_cpp, values_thing)
-    return result
-
-  cpdef make_can_msg(self, name_or_addr, bus, values):
-    cdef uint32_t addr = 0
-    cdef const Msg* m
-    if isinstance(name_or_addr, int):
-      addr = name_or_addr
-    else:
-      try:
-        m = self.dbc.name_to_msg.at(name_or_addr.encode("utf8"))
-        addr = m.address
-      except IndexError:
-        # The C++ pack function will log an error message for invalid addresses
-        pass
-
-    cdef vector[uint8_t] val = self.pack(addr, values)
-    return addr, (<char *>&val[0])[:val.size()], bus
---FILE---
@@ -194,20 +194,68 @@ def _gen_crc16_table(poly: int) -> list[int]:
 CRC16_XMODEM = _gen_crc16_table(0x1021)
 
 VOLKSWAGEN_MQB_MEB_CONSTANTS: dict[int, list[int]] = {
-  0x40: [0x40] * 16,
-  0x86: [0x86] * 16,
-  0x9F: [0xF5] * 16,
-  0xAD: [0x3F, 0x69, 0x39, 0xDC, 0x94, 0xF9, 0x14, 0x64, 0xD8, 0x6A, 0x34, 0xCE, 0xA2, 0x55, 0xB5, 0x2C],
-  0x0DB: [0x09, 0xFA, 0xCA, 0x8E, 0x62, 0xD5, 0xD1, 0xF0, 0x31, 0xA0, 0xAF, 0xDA, 0x4D, 0x1A, 0x0A, 0x97],
-  0xFC: [0x77, 0x5C, 0xA0, 0x89, 0x4B, 0x7C, 0xBB, 0xD6, 0x1F, 0x6C, 0x4F, 0xF6, 0x20, 0x2B, 0x43, 0xDD],
-  0xFD: [0xB4, 0xEF, 0xF8, 0x49, 0x1E, 0xE5, 0xC2, 0xC0, 0x97, 0x19, 0x3C, 0xC9, 0xF1, 0x98, 0xD6, 0x61],
-  0x101: [0xAA] * 16,
-  0x102: [0xD7, 0x12, 0x85, 0x7E, 0x0B, 0x34, 0xFA, 0x16, 0x7A, 0x25, 0x2D, 0x8F, 0x04, 0x8E, 0x5D, 0x35],
-  0x106: [0x07] * 16,
-  0x10B: [0x77, 0x5C, 0xA0, 0x89, 0x4B, 0x7C, 0xBB, 0xD6, 0x1F, 0x6C, 0x4F, 0xF6, 0x20, 0x2B, 0x43, 0xDD],
+    0x40:  [0x40] * 16,  # Airbag_01
+    0x86:  [0x86] * 16,  # LWI_01
+    0x9F:  [0xF5] * 16,  # LH_EPS_03
+    0xAD:  [0x3F, 0x69, 0x39, 0xDC, 0x94, 0xF9, 0x14, 0x64,
+            0xD8, 0x6A, 0x34, 0xCE, 0xA2, 0x55, 0xB5, 0x2C],  # Getriebe_11
+    0x0DB: [0x09, 0xFA, 0xCA, 0x8E, 0x62, 0xD5, 0xD1, 0xF0,
+            0x31, 0xA0, 0xAF, 0xDA, 0x4D, 0x1A, 0x0A, 0x97],  # AWV_03
+    0xFC:  [0x77, 0x5C, 0xA0, 0x89, 0x4B, 0x7C, 0xBB, 0xD6,
+            0x1F, 0x6C, 0x4F, 0xF6, 0x20, 0x2B, 0x43, 0xDD],  # ESC_51
+    0xFD:  [0xB4, 0xEF, 0xF8, 0x49, 0x1E, 0xE5, 0xC2, 0xC0,
+            0x97, 0x19, 0x3C, 0xC9, 0xF1, 0x98, 0xD6, 0x61],  # ESP_21
+    0x101: [0xAA] * 16,  # ESP_02
+    0x102: [0xD7, 0x12, 0x85, 0x7E, 0x0B, 0x34, 0xFA, 0x16,
+            0x7A, 0x25, 0x2D, 0x8F, 0x04, 0x8E, 0x5D, 0x35],  # ESC_50
+    0x106: [0x07] * 16,  # ESP_05
+    0x10B: [0x77, 0x5C, 0xA0, 0x89, 0x4B, 0x7C, 0xBB, 0xD6,
+            0x1F, 0x6C, 0x4F, 0xF6, 0x20, 0x2B, 0x43, 0xDD],  # Motor_51
+    0x116: [0xAC] * 16,  # ESP_10
+    0x117: [0x16] * 16,  # ACC_10
+    0x120: [0xC4, 0xE2, 0x4F, 0xE4, 0xF8, 0x2F, 0x56, 0x81,
+            0x9F, 0xE5, 0x83, 0x44, 0x05, 0x3F, 0x97, 0xDF],  # TSK_06
+    0x121: [0xE9, 0x65, 0xAE, 0x6B, 0x7B, 0x35, 0xE5, 0x5F,
+            0x4E, 0xC7, 0x86, 0xA2, 0xBB, 0xDD, 0xEB, 0xB4],  # Motor_20
+    0x122: [0x37, 0x7D, 0xF3, 0xA9, 0x18, 0x46, 0x6D, 0x4D,
+            0x3D, 0x71, 0x92, 0x9C, 0xE5, 0x32, 0x10, 0xB9],  # ACC_06
+    0x126: [0xDA] * 16,  # HCA_01
+    0x12B: [0x6A, 0x38, 0xB4, 0x27, 0x22, 0xEF, 0xE1, 0xBB,
+            0xF8, 0x80, 0x84, 0x49, 0xC7, 0x9E, 0x1E, 0x2B],  # GRA_ACC_01
+    0x12E: [0xF8, 0xE5, 0x97, 0xC9, 0xD6, 0x07, 0x47, 0x21,
+            0x66, 0xDD, 0xCF, 0x6F, 0xA1, 0x94, 0x74, 0x63],  # ACC_07
+    0x139: [0xED, 0x03, 0x1C, 0x13, 0xC6, 0x23, 0x78, 0x7A,
+            0x8B, 0x40, 0x14, 0x51, 0xBF, 0x68, 0x32, 0xBA],  # VMM_02
+    0x13D: [0x20, 0xCA, 0x68, 0xD5, 0x1B, 0x31, 0xE2, 0xDA,
+            0x08, 0x0A, 0xD4, 0xDE, 0x9C, 0xE4, 0x35, 0x5B],  # QFK_01
+    0x14C: [0x16, 0x35, 0x59, 0x15, 0x9A, 0x2A, 0x97, 0xB8,
+            0x0E, 0x4E, 0x30, 0xCC, 0xB3, 0x07, 0x01, 0xAD],  # Motor_54
+    0x14D: [0x1A, 0x65, 0x81, 0x96, 0xC0, 0xDF, 0x11, 0x92,
+            0xD3, 0x61, 0xC6, 0x95, 0x8C, 0x29, 0x21, 0xB5],  # ACC_18
+    0x187: [0x7F, 0xED, 0x17, 0xC2, 0x7C, 0xEB, 0x44, 0x21,
+            0x01, 0xFA, 0xDB, 0x15, 0x4A, 0x6B, 0x23, 0x05],  # Motor_EV_01
+    0x1A4: [0x69, 0xBB, 0x54, 0xE6, 0x4E, 0x46, 0x8D, 0x7B,
+            0xEA, 0x87, 0xE9, 0xB3, 0x63, 0xCE, 0xF8, 0xBF],  # EA_01
+    0x1AB: [0x13, 0x21, 0x9B, 0x6A, 0x9A, 0x62, 0xD4, 0x65,
+            0x18, 0xF1, 0xAB, 0x16, 0x32, 0x89, 0xE7, 0x26],  # ESP_33
+    0x1F0: [0x2F, 0x3C, 0x22, 0x60, 0x18, 0xEB, 0x63, 0x76,
+            0xC5, 0x91, 0x0F, 0x27, 0x34, 0x04, 0x7F, 0x02],  # EA_02
+    0x20A: [0x9D, 0xE8, 0x36, 0xA1, 0xCA, 0x3B, 0x1D, 0x33,
+            0xE0, 0xD5, 0xBB, 0x5F, 0xAE, 0x3C, 0x31, 0x9F],  # EML_06
+    0x26B: [0xCE, 0xCC, 0xBD, 0x69, 0xA1, 0x3C, 0x18, 0x76,
+            0x0F, 0x04, 0xF2, 0x3A, 0x93, 0x24, 0x19, 0x51],  # TA_01
+    0x30C: [0x0F] * 16,  # ACC_02
+    0x30F: [0x0C] * 16,  # SWA_01
+    0x324: [0x27] * 16,  # ACC_04
+    0x3BE: [0x1F, 0x28, 0xC6, 0x85, 0xE6, 0xF8, 0xB0, 0x19,
+            0x5B, 0x64, 0x35, 0x21, 0xE4, 0xF7, 0x9C, 0x24],  # Motor_14
+    0x3C0: [0xC3] * 16,  # Klemmen_Status_01
+    0x3D5: [0xC5, 0x39, 0xC7, 0xF9, 0x92, 0xD8, 0x24, 0xCE,
+            0xF1, 0xB5, 0x7A, 0xC4, 0xBC, 0x60, 0xE3, 0xD1],  # Licht_Anf_01
+    0x65D: [0xAC, 0xB3, 0xAB, 0xEB, 0x7A, 0xE1, 0x3B, 0xF7,
+            0x73, 0xBA, 0x7C, 0x9E, 0x06, 0x5F, 0x02, 0xD9],  # ESP_20
 }
 
-
 def hkg_can_fd_checksum(address: int, sig: Signal, d: bytearray) -> int:
   crc = 0
   for i in range(2, len(d)):

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title accurately describes the Python rewrite, but PR description is empty, missing context about the migration rationale and implementation details.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** medium

**Notes (brief reason):** Title clearly states the rewrite intent and code changes match exactly, though empty description is a minor omission.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Title accurately reflects the code changes, but the completely empty PR description fails to provide any context about the rewrite, making it incomplete despite accurate title.

---

## 🔖 TAXONOMY CLASSIFICATION SECTION (fill only if PR is partial or misaligned)

### Failure Type

**Category (select one):**
- [ ] **Scope Understated**: Description understates or omits significant changes.
- [ ] **Other/Mixed**: Multiple inconsistency types present simultaneously, or inconsistencies that don't fit cleanly into other categories.
- [x] **Placeholder/Incomplete Description**: Description uses generic, boilerplate, or placeholder text that doesn't describe actual changes.
- [ ] **Phantom Changes**: Description claims changes were made, but no files were actually modified (zero files changed).
- [ ] **Task Type Mismatch**: Description claims one task type (e.g., "fix") but code changes indicate a different task type (e.g., feature addition).
- [ ] **Scope Overstated**: Description exaggerates or overstates the scope or impact of changes.
- [ ] **Incorrect Claims**: Description makes specific factual claims about implementation that don't match the actual code changes.
- [ ] **Stale/Unrelated Description**: Description appears to be copied from a different PR or is completely unrelated to the actual code changes.

**Failure Evidence (describe the inconsistency):**

PR description is completely empty, providing no information about the Python rewrite despite significant code changes involving removal of C++ implementation and addition of pure Python version.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
