"""
A value with an associated liklihood
"""
from waveTools.curves import CurveBase,Percent


class LikelyValue:
    """
    A value with an associated liklihood
    """
    def __init__(self,value:float,likelihood:CurveBase[Percent]):
        self.value=value
        self.likelihood=likelihood
