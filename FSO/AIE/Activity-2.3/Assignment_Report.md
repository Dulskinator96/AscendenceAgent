# Activity 2.3 — Building a Rule-Based AI System with Python

**Course:** Artificial Intelligence (AIE), Week 2. **Date:** December 2026.
**Selected project:** Intelligent Computer Diagnostic Assistant.

## Part 1 — Three Initial Project Ideas

### Idea 1 — Intelligent Computer Diagnostic Assistant
An interactive troubleshooting assistant for internet, computer performance, Python environment and application-startup problems. A predefined menu selects a problem category; IF–THEN rules ask one focused yes/no question and return a safe, explainable recommendation.

### Idea 2 — Adaptive Strategy Game Advisor
A system that recommends attacking, defending or resource gathering based on a strategy game's resource supply, enemies and base condition. IF the base is threatened, THEN prioritize defense; ELSE IF resources are low, THEN gather; ELSE consider advancing. Rules have explicit precedence.

### Idea 3 — Local AI Model Selection Advisor
A system that recommends broad categories of locally hosted AI models based on the user's hardware and intended task. IF resource information is missing, THEN request details; ELSE IF estimated memory requirements exceed hardware capacity, THEN suggest a smaller configuration; ELSE recommend a suitable class of model. It would not pretend to benchmark real models.

### Selected Idea and Justification
I selected the Intelligent Computer Diagnostic Assistant because it addresses common, practical technical problems and makes the reasoning behind each recommendation understandable. The project also demonstrates the difference between explicit expert-system rules and machine-learning predictions, while letting me test clearly defined conditions without paid tools or external libraries.

## Part 2 — IF–THEN Rule Specification

Input is a selected issue (1–4) followed by a yes/no answer. Convert the answer to lowercase and remove spaces. **Validation precedes diagnosis.**

1. IF issue selection is `0`, THEN exit safely.
2. IF issue selection is not `0`–`4`, THEN request a valid selection.
3. IF a follow-up is neither `yes` nor `no`, THEN output `VALIDATION` without diagnosing.
4. IF issue = internet AND connected = no, THEN `NET-1`: connect to Wi-Fi/Ethernet.
5. IF issue = internet AND connected = yes, THEN `NET-2`: check another website/router.
6. IF issue = slow computer AND many apps = yes, THEN `PERF-1`: close unnecessary apps and examine Task Manager.
7. IF issue = slow computer AND many apps = no, THEN `PERF-2`: check disk space and save before restarting.
8. IF issue = Python not found AND Ubuntu/WSL = yes, THEN `PY-1`: check `python3 --version` inside Ubuntu.
9. IF issue = Python not found AND Ubuntu/WSL = no, THEN `PY-2`: use/install an official Python interpreter.
10. IF issue = app cannot open AND error appears = yes, THEN `APP-1`: inspect error and dependencies.
11. IF issue = app cannot open AND error appears = no, THEN `APP-2`: start from installed location/check Task Manager.
12. ELSE unknown internal issue selection → `UNKNOWN` (fail safely).

Four mutually exclusive diagnostic categories each have two explicitly defined branches. No diagnosis is learned from data; no system settings are modified.

## Part 3 — Python Implementation

The files `diagnostic_assistant.py`, `requirements.txt`, and `test_diagnostic_assistant.py` are included in this directory. The `main()` function prompts the user using `input()`, `follow_up()` selects the yes/no question, and `recommend()` uses Python `if`/`elif`/`else` conditions to return a rule ID and the output message. Comments explain rule precedence and the fallback. No third-party packages are needed.

Run with:

```bash
python3 diagnostic_assistant.py
python3 -m unittest -v
```

## Part 4 — Observed Test Results

These cases were executed against the submitted Python code in a separate Linux container (not yet independently rerun on the student's WSL machine).

| Case | User input | Observed rule | Actual output |
|---|---|---|---|
| 1 | Issue 1, no | `NET-1` | Connect to Wi-Fi or Ethernet, then retry the connection. |
| 2 | Issue 2, yes | `PERF-1` | Close unnecessary applications and check Task Manager for heavy resource use. |
| 3 | Issue 3, yes | `PY-1` | Use python3 --version inside Ubuntu; verify the terminal is connected to WSL. |
| 4 (negative) | Issue 4, maybe | `VALIDATION` | Please answer yes or no. |

Automated `unittest`: **3 test methods passed**, including assertions covering **8 distinct valid rule branches** and both invalid-input and unsupported-issue fallbacks. The tests were run in the assistant's Linux environment; WSL-local reproduction and LMS instructor grading remain unverified.

## Part 5 — Reflection (~326 words)

My project is a rule-based computer diagnostic assistant. The program asks a user to choose a technical problem, then asks one follow-up question about that specific situation. Python conditionals select a recommendation from a predefined set of rules. For example, if a user selects an internet connection problem and says the device is not connected to a network, the assistant recommends checking Wi-Fi or Ethernet. Each response includes a rule identifier so the user can see which decision was applied. The program does not inspect or modify the computer, so its recommendations remain educational guidance rather than automatic repairs.

I used an AI assistant to brainstorm three possible projects, organize the diagnostic rules, write modular Python functions, and construct tests. The main design challenge was making the rules specific enough to produce different answers without allowing the program to invent diagnoses. An early concern was the possibility of ambiguous or unsupported answers; the implementation therefore validates yes/no responses before applying a diagnostic rule. Another challenge was keeping the project suitable for a beginner assignment instead of adding complex features that would hide the basic conditional logic. We addressed that by separating the input interface, the follow-up questions, and the decision function.

Testing helped connect the written logic to actual results. I checked multiple problems and responses, including a missing network connection, high application usage, a Python environment issue, and an invalid answer. Additional automated tests covered all eight valid rule branches as well as fallback behavior. The observed outputs matched the programmed decisions in these tests.

Compared with modern machine-learning systems, this assistant has no learned model and cannot generalize from training examples. It works only with problems and conditions that a developer explicitly defined. That makes its decisions predictable and easy to explain, but also limits its flexibility. This exercise helped me understand why expert systems can be useful in narrow, well-defined situations and why they become harder to maintain as their rule sets grow.

---

**Example consulted:** [Instructor's sample project](https://github.com/Chelsea-Myers/Artificial_Intelligence_Ecosystem/tree/main/Rule_Based_AI_System_Example). This submission uses an independent topic, implementation and test cases.
