### To add C12 license later

"""Command-line interface for generating benchmarks."""
from __future__ import annotations

import argparse
import sys
from importlib import metadata
from pathlib import Path
import os

from mqt.bench.targets.devices import get_device
from mqt.bench.targets.gatesets import get_target_for_gateset
from mqt.bench.benchmark_generation import BenchmarkLevel, get_benchmark
from mqt.bench.output import OutputFormat, generate_filename, save_circuit, write_circuit

from qiskit_experiments.framework import BatchExperiment
###Import C12 simulator
from qiskit_backend.c12sim_backend import C12simBackend

backend = C12simBackend(idle=True, num_qubits=13)### C12's backend with idle qubit errors

target = get_device("c12sim")
level = BenchmarkLevel.MAPPED
dir = "c12result"
if not os.path.exists(dir):
    os.makedirs(dir)
 # Generate circuit
for benchmark in ["bv","ghz"]:
   for circuit_size in [2,4]:
        for opt_level in [2,3]:
            circuit = get_benchmark(
                benchmark=benchmark,
                level=level,
                circuit_size=circuit_size,
                target=target,
                opt_level=opt_level,
                generate_mirror_circuit=False,
                random_parameters=True,
            )

            try:
                fmt = OutputFormat("qasm2")
            except ValueError:
                msg = f"Unknown output format: {args.output_format}"
                raise ValueError(msg) from None

            # For QASM outputs, serialize and print
            if fmt in (OutputFormat.QASM2, OutputFormat.QASM3):
                with open(os.path.join(dir, f"{benchmark}_{circuit_size}_{opt_level}.qasm2"), 'w') as f:
                    write_circuit(
                        circuit,
                        f,
                        level,
                        fmt,
                        target
                    )
            
        
            circuit.run(backend, shots=100).block_for_results()