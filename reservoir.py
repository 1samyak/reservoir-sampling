"""Streaming uniform sampling without replacement."""
from random import Random


def sample_stream(iterable, k, *, seed=None):
    """Return at most k items, uniformly sampled over item positions.

    A seed makes repeated runs over identical inputs reproducible. The
    returned list is not guaranteed to be in original stream order.
    """
    if not isinstance(k, int) or isinstance(k, bool) or k < 0:
        raise ValueError("k must be a nonnegative integer")
    if k == 0:
        return []
    rng = Random(seed)
    sample = []
    for index, item in enumerate(iterable):
        if index < k:
            sample.append(item)
        else:
            slot = rng.randrange(index + 1)
            if slot < k:
                sample[slot] = item
    return sample
