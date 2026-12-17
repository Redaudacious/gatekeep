"""Testele contractului sar cât timp partea lor nu e scrisă. De la legare (Mihai 4), SARE e False și o parte lipsă pică."""

import functools
import unittest

SARE = False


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
