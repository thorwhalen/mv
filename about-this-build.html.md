# About this build

This documentation was built on **2026-12-24 10:06 UTC** from commit 04cd38a on branch main, for **mv 0.0.12** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 04cd38adcaaf4ff81a5ba4c7745c9bcdd8d42316 |
| Branch              | main                                     |
| Tags at this commit | 0.0.12                                   |
| Working tree        | clean                                    |
| Remote              | https://github.com/thorwhalen/mv         |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | thorwhalen/mv                                                                 |
| Run          | 51561635755                                                                   |
| Ref          | refs/heads/main                                                               |
| Event commit | bc49d4ad48626f49d8f69c0da10131ceaa3b5dfc (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                         |
|---------------|-----------------------------------------|
| theme         | auto (Sphinx theme sphinxawesome_theme) |
| accent        | #923521                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.0.12, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/thorwhalen/mv && cd mv
git checkout 04cd38adcaaf4ff81a5ba4c7745c9bcdd8d42316
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
