import signal
# Windows compatibility patch for missing signals
try:
    for sig in ['SIGHUP', 'SIGTSTP', 'SIGCONT', 'SIGQUIT', 'SIGCHLD', 'SIGUSR1', 'SIGUSR2']:
        if not hasattr(signal, sig):
            setattr(signal, sig, 1)
except ValueError:
    pass

import crewai_tools
import crewai
print("crewai_tools dir:", dir(crewai_tools))
try:
    from crewai_tools import BaseTool
    print("BaseTool found in crewai_tools")
except ImportError:
    print("BaseTool NOT found in crewai_tools")

try:
    from crewai.tools import BaseTool
    print("BaseTool found in crewai.tools")
except ImportError:
    print("BaseTool NOT found in crewai.tools")

try:
    from crewai_tools import tool
    print("tool decorator found in crewai_tools")
except ImportError:
    print("tool decorator NOT found in crewai_tools")
