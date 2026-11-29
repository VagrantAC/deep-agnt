def is_retryable(error):
    status = getattr(error, "status", None)
    return status in [429, 529]


def backoff_delay(attempt, base=0.5):
    return base * 2 ** attempt


def retry_after(headers):
    try:
        return int(headers.get("Retry-After"))
    except (ValueError, TypeError, AttributeError):
        return None


def call_with_retry(fn, attempts=4, base=0.5, sleep=time.sleep):
    for i in range(attempts):
        try:
            return fn()
        except APIError as e:
            if not is_retryable(e) or i + 1 == attempts:
                raise
            sleep(backoff_delay(i, base))
