# Copyright (c) 2023 - 2025 Chair for Design Automation, TUM
# Copyright (c) 2025 Munich Quantum Software Company GmbH
# All rights reserved.
#
# SPDX-License-Identifier: MIT
#
# Licensed under the MIT License

"""Module to manage IBM devices."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING

from ._registry import register_device

if TYPE_CHECKING:
    from qiskit.transpiler import Target

from qiskit.providers.fake_provider import GenericBackendV2

from ..gatesets import get_gateset

logger = logging.getLogger(__name__)

DEFAULT_SEED = 42


@register_device("c12sim")
def get_c12sim() -> Target:
    """Get the target for a 13(23)-qubit C12 internal emulator architecture."""
    

    n = 13
    cmap = []
    for i in range(n):
        for j in range(n):
            cmap.append([j,i])

    backend = GenericBackendV2(
        num_qubits=n, coupling_map=cmap, basis_gates=get_gateset("c12sim"), noise_info=True, seed=DEFAULT_SEED
    )
    target = backend.target
    target.description = "c12sim"
    return target




