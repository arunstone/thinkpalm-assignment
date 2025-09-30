import time
import functools

def rerun_on_failure(max_retries=2, delay=1):
    """
    Decorator to rerun a test function if it raises an exception.
    
    Args:
        max_retries (int): Number of retries before failing.
        delay (int): Seconds to wait between retries.
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts <= max_retries:
                try:
                    return func(*args, **kwargs)
                except AssertionError as e:
                    attempts += 1
                    if attempts > max_retries:
                        raise
                    print(f"[RERUN] {func.__name__} failed, retry {attempts}/{max_retries} after {delay}s...")
                    time.sleep(delay)
        return wrapper
    return decorator
