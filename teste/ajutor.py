"""Testele contractului sar cât timp partea lor nu e scrisă. La legare (Mihai 4), SARE devine False."""

import functools
import unittest

SARE = True


def contract(functie):
    @functools.wraps(functie)
    def test(*a, **k):
        try:
            return functie(*a, **k)
        except NotImplementedError as e:
            if SARE:
                raise unittest.SkipTest(f"nescris încă: {e}") from None
            raise

    return test
