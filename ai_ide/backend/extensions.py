import subprocess

def run_extension(path):
    subprocess.run(["node", path], timeout=3)