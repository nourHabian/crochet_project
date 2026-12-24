def validate_stitch_count(previous_count, increases, decreases, reported_count):
    expected_count = previous_count + increases - decreases

    if expected_count == reported_count:
        return {
            "valid": True,
            "expected_count": expected_count,
            "reported_count": reported_count,
            "message": "Stitch count is correct."
        }

    return {
        "valid": False,
        "expected_count": expected_count,
        "reported_count": reported_count,
        "message": (
            f"Expected {expected_count} stitches, "
            f"but the pattern reports {reported_count}."
        )
    }