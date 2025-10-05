import os
import psutil
import subprocess

# -------------------------------
# Config
# -------------------------------
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
COMPOSE_FILE = os.path.join(SCRIPT_DIR, "docker-compose.yml")  # single merged compose

# Default ports
PORTS = {
    "Postgres": 5432,
    "Httpbin": 8080,
    "Allure": 5051
}

# -------------------------------
# Utility functions
# -------------------------------
def is_port_in_use(port):
    """Check if a port is in use."""
    for conn in psutil.net_connections(kind="inet"):
        if conn.laddr.port == port:
            pid = conn.pid
            try:
                proc = psutil.Process(pid)
                if proc.name().lower() in ["com.docker.backend.exe", "dockerd.exe"]:
                    continue
                return pid
            except psutil.NoSuchProcess:
                continue
    return None

def kill_port(pid):
    """Kill a process by PID."""
    try:
        proc = psutil.Process(pid)
        proc.kill()
        print(f"✅ Process {pid} ({proc.name()}) killed. Port is now free.")
    except Exception as e:
        print(f"❌ Failed to kill process {pid}: {e}")
        exit(1)

def check_port(service, port):
    """Check a port and prompt user if in use. Returns free port."""
    while True:
        pid = is_port_in_use(port)
        if pid:
            proc = psutil.Process(pid)
            print(f"⚠️  {service} port {port} is in use by PID {pid} ({proc.name()})")
            choice = input(f"Do you want to kill this process to free {service} port {port}? [y/N]: ").strip().lower()
            if choice == "y":
                kill_port(pid)
                return port
            else:
                new_port = input(f"Enter a new port for {service}: ").strip()
                try:
                    port = int(new_port)
                except ValueError:
                    print("❌ Invalid port. Try again.")
                    continue
        else:
            print(f"✅ {service} port {port} is free.")
            return port

def run_docker_compose(cmd):
    """Run a docker-compose command with the merged compose file."""
    try:
        subprocess.run(
            ["docker-compose", "-f", COMPOSE_FILE] + cmd,
            cwd=SCRIPT_DIR,
            check=True
        )
    except subprocess.CalledProcessError as e:
        print(f"❌ Docker-compose command {' '.join(cmd)} failed: {e}")
        exit(1)

# -------------------------------
# Main workflow
# -------------------------------
def main():
    # Stop containers
    print("⚙️  Stopping containers if running...")
    run_docker_compose(["down"])

    # Check ports and get updated values
    for service in PORTS:
        PORTS[service] = check_port(service, PORTS[service])

    # Start containers
    print("🚀 Starting containers...")
    run_docker_compose(["up", "-d"])

    # Show running containers
    print("\n📦 Current running containers:")
    subprocess.run(["docker", "ps"])

# -------------------------------
# Entry point
# -------------------------------
if __name__ == "__main__":
    main()
