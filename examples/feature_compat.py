"""Compatibility helpers for feature detectors moved in OpenCV 5."""

import cv2 as cv


def create_feature(name):
    """Create a feature detector on both OpenCV 4.x and 5.x."""
    factory = getattr(cv, f"{name}_create", None)
    if factory is not None:
        return factory()

    feature_class = getattr(cv, f"xfeatures2d_{name}", None)
    if feature_class is not None:
        return feature_class.create()

    raise RuntimeError(f"This OpenCV build does not provide the {name} feature detector")
