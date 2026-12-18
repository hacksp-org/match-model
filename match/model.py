"""The matching model. This is the part to write."""

import numpy as np


def vectorize(profile_tags, all_tags):
    """Turn a list of tags into a vector with one position per tag in all_tags."""
    raise NotImplementedError


def similarity(a, b):
    """Return a number that says how much two vectors match."""
    raise NotImplementedError


def best_matches(me, profiles, all_tags, top=3):
    """Return the `top` profiles closest to `me`, best first, with their scores."""
    raise NotImplementedError
