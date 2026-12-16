import nox

# imports all nox task provided by the toolbox
from exasol.toolbox.nox.tasks import *

# default actions to be run if nothing is explicitly specified with the -s option
nox.options.sessions = ["format:fix"]


import subprocess
import os
@nox.session(name="x", python=False)
def x(session: nox.Session):
    subprocess.run("which poetry".split())
    subprocess.run(["poetry", "export", "--format=requirements.txt"], env=os.environ.copy())
