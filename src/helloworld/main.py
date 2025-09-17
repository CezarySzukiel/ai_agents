#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from helloworld.crew import HelloWorld


def run():
    """
    Run the crew
    """
    inputs = {
        "text": "The pair of hiking is sturdy."
    }

    try:
        HelloWorld().crew().kickoff(inputs=inputs)

    except Exception as exc:
        raise Exception(f"Error running the crew: {exc}") from exc

