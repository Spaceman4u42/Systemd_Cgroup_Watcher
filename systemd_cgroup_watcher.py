import os, json
print(json.dumps(dict(tool='Systemd_Cgroup_Watcher',load=os.getloadavg())))
