import unittest
from reservoir import sample_stream


class TestReservoir(unittest.TestCase):
    def test_small_stream(self):
        self.assertEqual(sample_stream(iter([1, 2]), 5, seed=42), [1, 2])

    def test_sample_size_and_uniqueness(self):
        sample = sample_stream(range(100), 12, seed=4)
        self.assertEqual(len(sample), 12)
        self.assertEqual(len(set(sample)), 12)
        self.assertTrue(all(0 <= value < 100 for value in sample))

    def test_repeatable_seed(self):
        self.assertEqual(sample_stream(range(100), 10, seed=193),
                         sample_stream(iter(range(100)), 10, seed=193))

    def test_zero_does_not_consume(self):
        def broken():
            raise AssertionError("must not consume")
            yield 1
        self.assertEqual(sample_stream(broken(), 0), [])

    def test_negative_k(self):
        with self.assertRaises(ValueError):
            sample_stream([], -1)

    def test_uniformity_sanity(self):
        counts = [0] * 5
        for seed in range(2000):
            counts[sample_stream(range(5), 1, seed=seed)[0]] += 1
        self.assertTrue(all(330 <= count <= 470 for count in counts), counts)


if __name__ == "__main__":
    unittest.main()
