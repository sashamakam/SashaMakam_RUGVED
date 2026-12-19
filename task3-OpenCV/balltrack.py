"""Track a green ball in a video. Press d or Escape to exit."""
import argparse
from collections import deque

import cv2 as cv
import numpy as np


def locate_ball(frame):
    """Return the filtered image and center, or None when the ball is missing."""
    hsv = cv.cvtColor(frame, cv.COLOR_BGR2HSV)
    mask = cv.inRange(hsv, np.array([35, 60, 60]), np.array([85, 255, 255]))
    ball = cv.bitwise_and(frame, frame, mask=mask)
    contours, _ = cv.findContours(mask, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)
    if not contours:
        return ball, None
    (x, y), radius = cv.minEnclosingCircle(max(contours, key=cv.contourArea))
    if radius <= 10:
        return ball, None
    center = int(x), int(y)
    cv.circle(ball, center, int(radius), (0, 255, 255), 2)
    cv.circle(ball, center, 5, (0, 0, 255), -1)
    return ball, center


def track(path):
    video = cv.VideoCapture(path)
    points = deque(maxlen=27)
    try:
        if not video.isOpened():
            raise SystemExit(f"Could not open {path}")
        while True:
            ok, frame = video.read()
            if not ok:
                break
            ball, center = locate_ball(frame)
            points.appendleft(center)
            for previous, current in zip(points, list(points)[1:]):
                if previous is not None and current is not None:
                    cv.line(ball, previous, current, (0, 0, 255), 1)
            cv.imshow("Original", frame)
            cv.imshow("Ball trajectory", ball)
            if cv.waitKey(20) & 0xFF in (ord("d"), 27):
                break
    finally:
        video.release()
        cv.destroyAllWindows()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", nargs="?", default="Ball_Tracking.mp4")
    track(parser.parse_args().video)
