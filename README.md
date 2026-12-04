# python-utils-61

`python-utils-61` is a curated collection of high-performance utility functions designed to streamline repetitive Python development tasks. It focuses on reducing boilerplate code in data processing, file system management, and string manipulation.

## Features

*   **Robust File Operations:** Advanced wrappers for cross-platform path handling, directory synchronization, and recursive file filtering.
*   **Data Formatting Helpers:** Efficient tools for sanitizing JSON structures, converting complex nested dictionaries to CSV, and enforcing schema validation.
*   **Time & Performance Utilities:** Easy-to-use decorators for function execution timing and memory usage profiling in production environments.
*   **Type-Safe String Sanitization:** A suite of regex-based utilities for cleaning user input, slugifying text, and enforcing character encoding standards.

## Installation

Install the package via pip:

```bash
pip install python-utils-61
```

For development mode:

```bash
git clone https://github.com/Developer/python-utils-61.git
cd python-utils-61
pip install -e .
```

## Usage

Import the desired module to begin accelerating your workflow. Below is a quick example of the performance timer:

```python
from python_utils_61.perf import time_execution

@time_execution
def heavy_process():
    return [i**2 for i in range(1000000)]

# Console output: "heavy_process executed in 0.084s"
heavy_process()
```

For comprehensive details on all available modules, refer to the [documentation directory](./docs/).

## License

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.