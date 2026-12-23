# Reservoir Sampling

Draw an unbiased fixed-size sample from an iterable of unknown length using Algorithm R, with optional seeded reproducibility.

## Use

Python 3.10+; no external dependencies. From this directory:

```python
from reservoir import sample_stream

sample = sample_stream((i for i in range(100)), 5, seed=17)
assert len(sample) == 5
assert len(set(sample)) == 5
assert sample == sample_stream(range(100), 5, seed=17)
```

## Tests

```sh
python -m unittest -v
```

## Design and limitations

Algorithm R selects item positions uniformly without replacement by replacing an existing reservoir entry with probability k/(i+1) at each later item. It takes O(n) time and O(k) memory. Equal values at different positions may appear in the sample. This is finite-stream sampling, not a method for obtaining a uniform result from an infinite stream. Python's pseudo-random generator is not cryptographically secure.

## License

MIT.
