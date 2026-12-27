# python-utils-61

A comprehensive collection of production-ready Python utility functions designed to streamline daily development tasks. This library bridges common gaps in the standard library by providing high-performance helpers for data manipulation, file system operations, and performance profiling.

## Features

*   **Robust File Operations:** Advanced directory traversal and recursive file-type filtering with built-in error handling for permission-restricted systems.
*   **Performance Decorators:** Lightweight decorators for real-time execution timing and memory usage monitoring to optimize bottlenecks in your scripts.
*   **Data Validation Helpers:** Clean, chainable validators for complex dictionary structures and common input types to simplify API request parsing.
*   **Safe String Sanitization:** Optimized regex-based utilities for normalizing inputs, stripping malicious characters, and formatting logs for production visibility.

## Installation

Install the package directly from PyPI using `pip`:

```bash
pip install python-utils-61
```

Or clone the repository and install in editable mode:

```bash
git clone https://github.com/Developer/python-utils-61.git
cd python-utils-61
pip install -e .
```

## Basic Usage

Import specific utilities directly from the module to keep your namespace clean. Below is an example of using the timing decorator to profile a function:

```python
from python_utils_61.decorators import time_execution

@time_execution
def process_data(items):
    # Simulate heavy processing
    return [x**2 for x in items]

result = process_data(range(1000000))
# Output: Function 'process_data' executed in 0.084s
```

## License

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Distributed under the MIT License. See `LICENSE` for more information.