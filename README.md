# Ursina Neuro

![Python Version from PEP 621 TOML](https://img.shields.io/python/required-version-toml?tomlFilePath=https%3A%2F%2Fraw.githubusercontent.com%2FHarrisonTCodes%2Fursina-neuro%2Frefs%2Fheads%2Fmain%2Fpyproject.toml)
[![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
![Code-quality CI](https://github.com/HarrisonTCodes/ursina-neuro/actions/workflows/code-quality.yaml/badge.svg)
[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit)](https://pre-commit.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A Python package for rendering neural cell morphologies (neurons and glia) in 3D using [Ursina](https://www.ursinaengine.org/).

See also [Ursina Proteins](https://github.com/HarrisonTCodes/ursina-proteins), a sister package for rendering protein structures and official Ursina sample project.

![Example morphologies](./assets/example.png)

## Installation
You can clone the repo down and install dependencies with [uv](https://docs.astral.sh/uv/).
```bash
# Clone the repo
git clone https://github.com/HarrisonTCodes/ursina-neuro.git
cd ursina-neuro

# Install dependencies with uv
uv sync
```

## Usage
You can render morphologies from files in the [SWC](https://swc-specification.readthedocs.io/en/latest/) format. Many SWC files can be found at [NeuroMorpho.org](https://neuromorpho.org/).
You can use the library in an existing Ursina project by importing the `Morphology` class and creating an instance from an SWC file.
```python
from ursina_neuro.morphology import Morphology

Morphology("/path/to/file.swc")
```

You can also test the library out by running [demo.py](https://github.com/HarrisonTCodes/ursina-neuro/blob/main/src/demo.py). This script renders a simple scene with an example morphology ([a pyramidal neuron from a rhesus monkey](https://neuromorpho.org/neuron_info.jsp?neuron_name=cnic_001)).
```bash
uv run src/demo.py
```

## Contributions
Contributions are welcome. Please enable pre-commit hooks to catch and fix formatting/linting issues locally before raising a PR.
```bash
# Enable pre-commit hooks
uv run pre-commit install
```

## Data
Example morphologies are from [NeuroMorpho.org](https://neuromorpho.org/) (RRID:SCR_002145), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/):
- `cnic_001` (included in this repo): Wearne_Hof archive ([paper 1](https://doi.org/10.1016/S0306-4522%2802%2900305-6), [paper 2](https://doi.org/10.1093/cercor/13.9.950))
- `021804-3_ddaC-4-cd8_ch00`: Ye archive ([paper](https://doi.org/10.1523/JNEUROSCI.6307-10.2011))
- `Bub_5-19_c1_V2`: Briggs archive ([paper](https://doi.org/10.1016/j.neuron.2016.02.038))
