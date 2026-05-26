# app_starter.py

import subprocess
import sys
import time
import threading

# ============================================
# APPLICATION CONFIG
# ============================================

APPLICATIONS = [
    {
        "name": "OCR MCP Server",
        "command": [
            "uv",
            "run",
            "python",
            "mcp_servers/ocr_mcp_server.py",
        ],
    },
    {
        "name": "MongoDB MCP Server",
        "command": [
            "uv",
            "run",
            "python",
            "mcp_servers/db_mcp_server/mongodb_mcp_server.py",
        ],
    },
]


# ============================================
# STORE PROCESSES
# ============================================

RUNNING_PROCESSES = []


# ============================================
# ERROR LISTENER
# ============================================


def listen_for_errors(process, app_name):

    while True:

        output = process.stderr.readline()

        if not output:

            break

        print(f"\n[ERROR] [{app_name}] " f"{output.decode().strip()}")


# ============================================
# START APPLICATION
# ============================================


def start_application(app_config):

    app_name = app_config["name"]

    print(f"\nStarting: {app_name}")

    try:

        process = subprocess.Popen(
            app_config["command"],
            creationflags=(
                subprocess.CREATE_NEW_CONSOLE if sys.platform == "win32" else 0
            ),
            stderr=subprocess.PIPE,
            stdout=subprocess.PIPE,
            text=False,
        )

        RUNNING_PROCESSES.append(process)

        print(f"{app_name} started")

        # ====================================
        # START ERROR LISTENER THREAD
        # ====================================

        error_thread = threading.Thread(
            target=listen_for_errors, args=(process, app_name), daemon=True
        )

        error_thread.start()

        return True

    except Exception as error:

        print(f"\n[FAILED] [{app_name}] " f"{str(error)}")

        return False


# ============================================
# WAIT FOR APPLICATIONS
# ============================================


def wait_until_all_started():

    print("\nWaiting for applications...\n")

    time.sleep(5)

    failed_apps = []

    for index, process in enumerate(RUNNING_PROCESSES):

        return_code = process.poll()

        if return_code is not None:

            failed_apps.append(APPLICATIONS[index]["name"])

    if failed_apps:

        print("\n===================================")
        print("FAILED APPLICATIONS")
        print("===================================\n")

        for app in failed_apps:

            print(f"❌ {app}")

    else:

        print("\n===================================")
        print("ALL APPLICATIONS STARTED")
        print("===================================\n")



# ============================================
# MAIN
# ============================================


def main():

    print("\n===================================")
    print("STARTING ALL APPLICATIONS")
    print("===================================\n")

    for app in APPLICATIONS:

        start_application(app)

        time.sleep(1)

    wait_until_all_started()

# ============================================
# ENTRYPOINT
# ============================================

if __name__ == "__main__":
    main()