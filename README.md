# python-utils-61

A lightweight collection of utility functions designed to streamline repetitive Python development tasks. This library focuses on performance, readability, and minimizing boilerplate code in everyday scripting.

## Features

*   **File System Helpers:** Simplified wrappers for directory traversal, recursive file searching, and atomic file writes.
*   **Data Processing:** Robust decorators for timing function execution and memoization with optional TTL (Time-To-Live).
*   **String Manipulation:** Advanced cleaning utilities, including slugify methods and regex-based sensitive data masking.
*   **Configuration Manager:** A thread-safe singleton pattern for loading and merging environment variables or multi-format config files.

## Installation

Install the package via pip:

```bash
pip install python-utils-61
```

Or add it to your `requirements.txt`:

```text
python-utils-61>=1.0.0
```

## Basic Usage

The following example demonstrates how to use the timing decorator and the file search utility:

```python
from pyutils61.decorators import time_execution
from pyutils61.fs import find_files

# Measure execution time of a specific task
@time_execution
def process_data():
    files = find_files('./data', pattern='*.csv')
    return f"Processed {len(files)} files."

print(process_data())
```

## Contributing

Contributions are welcome! Please open an issue or submit a pull request if you have suggestions for new utilities or improvements to existing ones. Ensure that all new code includes corresponding unit tests in the `/tests` directory.

## License

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.