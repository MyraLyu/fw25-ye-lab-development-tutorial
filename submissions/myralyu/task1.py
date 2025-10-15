# submissions/myralyu/task1.py

"""
Copy this file to: submissions/<your-github-username>/task1.py
Then implement the functions. Do NOT import new modules, or change function names and signatures.
"""

def mean(values):
    """Return the arithmetic mean of a non-empty list of numbers."""
    # TODO 1: Replace the placeholder below with your code.
    # HINT: Use sum() and len().

    if not values:
        raise ValueError("mean() arg is an empty sequence")
    
    total = sum(values)
    count = len(values)

    return total/count

    #### End of TO-DO 1 ####

def moving_average(values, window):
    """
    Return a simple moving average list for the given window size.
    Example:
      values=[1,2,3,4], window=2 -> [1.5, 2.5, 3.5]
    """
    # TODO 2: Write your implementation here.
    # Remember: window must be positive and <= len(values).
    
    if window <= 0 or window > len(values):
        raise ValueError("window must be positive and <= len(values)")
    
    result = []
    for i in range(len(values) - window + 1):
        window_slice = values[i : i + window]
        avg = sum(window_slice) / window
        result.append(avg)

    return result

    #### End of TO-DO 2 ####

def top_k(values, k):
    """
    Return the largest k values in descending order.
    Stable for ties relative to original order among equals.
    """
    # TODO 3: Write your implementation here.
    # TIP: Use sorted(..., reverse=True)

    if (k < 0 or k > len(values)):
        raise ValueError("k must be between 0 and len(values)")
    
    return sorted(values, reverse = True)[:k]
    
    #### End of TO-DO 3 ####
