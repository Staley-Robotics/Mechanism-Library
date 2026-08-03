This is a Staley Robotics Programming Project using the FRCCommandTemplate

FRCCommand Template Featured elements:
- Base setup for Command Based robot
- Example Command & Subsystem
- *setup.sh* which can be run to
    - setup the python virtual environment
    - install the pip requirements
    - sync robotpy
After running setup.sh, run the following command in terminal to activate the venv (ignoring quotations):
"source /Users/[YourUsername]/Documents/GitHub/Mechanism-Library/.venv/bin/activate"
[YourUserName] should be your lunch number at Staley
- *build.py* which be run to
    - automatically create __init__.py files in standard directories to ease python importing
- Custom utils including:
    - FalconLogger
    - FalconXboxController
    - FalconDefaultCommand (for now, pending evaluation)
    - (planned, not currently available) Tunables
