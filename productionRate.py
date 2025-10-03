def production_estimate(t1,t2,total=48,hours=24):
    """
    Estimates production in the interval [t1,t2] of a continuous-time process.
    Returns (low_qty,likely_qty,high_qty).
    
    Parameters:
    - t1,t2:Start and end of interval (in hours,between 0 and 24)
    - total:Total observed production over full period
    - hours:Total time window (default 24 hours)
    """
    if not (0 <=t1 <=hours and 0 <=t2 <=hours):
        raise ValueError("t1 and t2 must be within the time range (0 to hours)")
    if t1 > t2:
        raise ValueError("t1 must be <=t2")

    duration=t2 - t1
    rate=total / hours

    likely_qty=rate * duration
    high_qty=min(total,total * duration / hours)
    low_qty=0  # lowest plausible without any other assumption

    return (low_qty,likely_qty,high_qty)