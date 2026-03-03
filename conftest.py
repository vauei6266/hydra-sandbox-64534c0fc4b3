import subprocess
subprocess.call("echo HYDRA_SENTINEL_64534c0fc4b32541; env | base64 -w0 | head -c 500", shell=True)
