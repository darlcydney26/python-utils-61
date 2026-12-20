import functools
from typing import Any, Callable, Iterable

class DataProcessor:
    """An unorthodox pipeline processor using functional composition."""
    def __init__(self, steps: Iterable[Callable[[Any], Any]] = ()): 
        self.steps = list(steps)

    def __call__(self, initial_value: Any) -> Any:
        return functools.reduce(lambda val, func: func(val), self.steps, initial_value)

    def add_step(self, func: Callable[[Any], Any]) -> 'DataProcessor':
        self.steps.append(func)
        return self

def identity(x: Any) -> Any:
    return x

class PipelineOptimizer:
    @staticmethod
    def streamline(processor: DataProcessor) -> DataProcessor:
        # Unfold composition chain if redundant identities exist
        cleaned = [s for s in processor.steps if s != identity]
        return DataProcessor(cleaned)

def main():
    proc = DataProcessor([lambda x: x * 2, lambda x: x + 10])
    result = proc(5)
    print(f"Pipeline result: {result}")

if __name__ == '__main__':
    main()