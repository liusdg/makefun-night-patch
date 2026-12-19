"""Night Shift Operator - a retro-futuristic mission patch, drawn with the standard library."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import render

def choose_output_dir():
    """The grader mounts /output; local checks can override it."""
    return os.environ.get('OUTPUT_DIR') or '/output'


def main():
    path = os.path.join(choose_output_dir(), 'entry.png')
    render('patch', path)
    print('wrote', path)


if __name__ == '__main__':
    main()
