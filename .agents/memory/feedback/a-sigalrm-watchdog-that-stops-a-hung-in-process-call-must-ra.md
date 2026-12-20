---
name: "a-sigalrm-watchdog-that-stops-a-hung-in-process-call-must-ra"
description: "Make a test watchdog raise a BaseException subclass, never TimeoutError: an except OSError in the code swallows it"
metadata:
  type: feedback
---

A SIGALRM watchdog that stops a hung in-process call must raise a BaseException subclass, and the caller must fail the test if the handler fired, whether or not the exception surfaced. TimeoutError is a subclass of OSError. Code under test that wraps its subprocess and file calls in except OSError (the session hook does, around each git call) reads the watchdog's exception as a failed call and goes on to a verdict, so a hang ends in a passing allow test. Found by the first review of steward Story 117.56 (2026-12-05) and reproduced with a git on PATH that sleeps. Also block the signal while restoring process state after the call (pthread_sigmask), and test the hang inside the code's own except OSError path, not only in main().
