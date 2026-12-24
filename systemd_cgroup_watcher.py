import subprocess
print(subprocess.check_output(("systemctl","--user","show","lucy.service","-p","MemoryCurrent,MemoryHigh,MemoryMax"),text=True))
