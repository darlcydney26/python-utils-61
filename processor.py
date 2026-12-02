import functools
import collections

class DataProcessor:
    def __init__(self, cache_size=128):
        self._cache_size = cache_size
        self._memo = collections.OrderedDict()

    def process_stream(self, data_stream):
        return [self._cached_transform(item) for item in data_stream]

    def _cached_transform(self, item):
        if item in self._memo:
            self._memo.move_to_end(item)
            return self._memo[item]
        
        result = self._complex_logic(item)
        self._memo[item] = result
        if len(self._memo) > self._cache_size:
            self._memo.popitem(last=False)
        return result

    def _complex_logic(self, val):
        return sum(pow(i, 3) for i in range(abs(val) % 100))