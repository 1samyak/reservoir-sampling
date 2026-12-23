# Reservoir sampling

An event stream may be too large to load and its size may be unknown. Algorithm R keeps a fixed-size reservoir while giving each observed item position the same probability of being sampled, provided the stream ends after a finite number of observations.

## Example

Python 3.10+, standard library:

```python
from reservoir import sample_stream
sample = sample_stream((f"event-{i}" for i in range(100)), 5, seed=17)
print(sample)
assert sample == sample_stream((f"event-{i}" for i in range(100)), 5, seed=17)
```

```text
['event-67', 'event-98', 'event-10', 'event-60', 'event-41']
```

Each new observation replaces a random reservoir position with probability `k/(i+1)` (zero-based `i`) once the reservoir is full. Runtime O(n), space O(k). Equal values at different positions can appear twice. The returned order is not stream order. A seed enables repeatable tests; the pseudorandom generator is not cryptographically secure.

```sh
python -m unittest -v
```

MIT.
