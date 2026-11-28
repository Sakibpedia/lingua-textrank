# lingua-textrank

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

> Extractive summarization with a TextRank graph over sentence similarity.

Part of [**Lingua Lab**](https://github.com/Sakibpedia/lingua-lab) — a family of small,
dependency-free analytical-linguistics libraries by [S M Nazmuz Sakib](https://github.com/Sakibpedia).

## Install

```bash
pip install -e .
```

No runtime dependencies — standard library only.

## Usage

```python
from lingua_textrank import summarize

print(summarize("Cats are independent. Cats need little care. Paris is rainy."))
```

## Design notes

Sentences are vertices; edges weight token overlap normalized by sentence length. A few power-iteration rounds rank the sentences, which are returned in their original order.

## Testing

```bash
pip install -e ".[dev]"
pytest
```

4 tests included.

## License

MIT © S M Nazmuz Sakib (2026).
