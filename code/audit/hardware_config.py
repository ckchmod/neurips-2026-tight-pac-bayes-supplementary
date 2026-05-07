#!/usr/bin/env python3

"""3xH100 hardware-throughput config for the Phase-29 audit run.

Changes only safe DataLoader throughput knobs for the 3xH100 cluster:
per-witness batch sizes, worker count, and prefetch settings.

Does NOT change:
- witness family identities
- sigma
- split logic
- certificate formulas
- audit formulas
- floating-point mode (still ordinary FP32 execution)
"""

from __future__ import annotations

import os
import sys
from copy import deepcopy
from typing import Any, cast

# Make sibling subdirs importable when this file is loaded from anywhere in code/.
_CODE_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _CODE_ROOT not in sys.path:
    sys.path.insert(0, _CODE_ROOT)

from audit.pipeline import WITNESSES as BASE_WITNESSES


CRC_H100_NUM_WORKERS = 8
CRC_H100_PIN_MEMORY = True
CRC_H100_PERSISTENT_WORKERS = True
CRC_H100_PREFETCH_FACTOR = 4


def get_crc_h100_witnesses() -> list[dict[str, Any]]:
    witnesses = cast(list[dict[str, Any]], deepcopy(BASE_WITNESSES))
    batch_overrides = {
        "ConvNeXt-Large": 32,
        "ViT-L/16": 16,
        "Swin-Tiny": 128,
        "EfficientNet-B0": 128,
        "ResNet-18": 128,
    }
    for witness in witnesses:
        display_name = witness["display_name"]
        if display_name in batch_overrides:
            witness["batch_size"] = batch_overrides[display_name]
    return witnesses
