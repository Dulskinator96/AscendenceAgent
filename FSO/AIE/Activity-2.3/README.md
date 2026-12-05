# Activity 2.3 — Building a Rule-Based AI System with Python

## Project
**Intelligent Computer Diagnostic Assistant.** An educational, interactive expert system built with deterministic Python rules; it does not use machine learning, APIs or third-party dependencies.

**Assignment report:** [Project report](./Assignment_Report.md).

## Run (Ubuntu / WSL 2)
```bash
python3 diagnostic_assistant.py
python3 -m unittest -v
```

The `requirements.txt` file declares that **no external Python packages are required**. This project runs on Python 3.10 or newer.

## Test Results
The program was run in a separate Linux container with the following inputs. The text after the arrow is the exact observed rule and recommended action:

- Issue `1`, answer `no` → `NET-1`: Connect to Wi-Fi or Ethernet, then retry the connection.
- Issue `2`, answer `yes` → `PERF-1`: Close unnecessary applications and check Task Manager for heavy resource use.
- Issue `3`, answer `yes` → `PY-1`: Use python3 --version inside Ubuntu; verify the terminal is connected to WSL.
- Issue `4`, answer `maybe` → `VALIDATION`: Please answer yes or no.

Unit tests: three unittest methods PASS, covering all eight valid rule combinations and two fallback scenarios. Actual tests were run in a separate Linux environment; the local WSL workstation has not independently rerun them.

**Scope:** This is a teaching demonstration. The program does not inspect computer hardware, query the network, modify configuration or guarantee a diagnosis.

**Reference:** The instructor's [sample submission](https://github.com/Chelsea-Myers/Artificial_Intelligence_Ecosystem/tree/main/Rule_Based_AI_System_Example) was reviewed for expected submission structure; this project uses a distinct topic and original code.
