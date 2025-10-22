# Lab 1 — Windows Privilege Escalation

**Purpose:** Practice escalating privileges on a Windows VM.

**Target:** Windows 10 (lab VM)

**Tools Used:** WinPEAS, PowerUp, netstat, tasklist

**Summary / Steps:**
1. Performed initial enumeration with `netstat -ano` and `tasklist`.
2. Ran WinPEAS to identify potential privilege escalation vectors.
3. Found a misconfigured service running as SYSTEM with an executable located in a user-writable folder.
4. Replaced the executable with a reverse-shell payload (lab environment only) and restarted the service.
5. Obtained SYSTEM privileges.

**Outcome:** Successfully escalated from a low-privilege user to SYSTEM by exploiting a writable service executable.

**What I learned:**
- How to use WinPEAS to quickly surface misconfigurations.
- The importance of file permissions for services.
- Safe handling and documentation of exploit steps in a lab environment.

**Screenshots / Evidence:**
- (Attach screenshots of WinPEAS output and proof of SYSTEM privileges)
