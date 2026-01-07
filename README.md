# Phishing Campaign Simulator (Local Testing Only)

Short Flask-based simulator that renders a login page and records submitted credentials to `logs.txt`. This repository is intended for authorized security testing, training, and educational use only.

**Disclaimer & Ethics**
- Use this project only with explicit authorization from the target organization or account owner.
- Do NOT use this code to attempt phishing, social-engineering, or other malicious activities against people who have not consented.
- Always follow applicable laws, corporate policies, and ethical guidelines when running tests.

## Prerequisites
- Python 3.8+
- Flask (install via `pip install Flask`)

## Quick Start (Local)
1. (Optional) Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install Flask (if not already installed):

```bash
pip install Flask
```

3. Run the server:

```bash
python3 server.py
```

4. Open a browser to `http://127.0.0.1:5000` to view the login page. Submissions are appended to `logs.txt` and the success page is shown after a POST.

## Repository Files
- `server.py` — Flask app serving the login and success pages and appending submissions to `logs.txt`.
- `templates/login.html` — Login form served to users.
- `templates/success.html` — Shown after a POST submission.
- `logs.txt` — Plaintext file where submitted form data is appended.
- `user.json` — (Optional) sample data file used by the project.

## Notes & Safety
- This project stores submitted data in plaintext in `logs.txt`. Treat any captured data as sensitive and delete or sanitize logs after authorized testing.
- Restrict access to any systems used for testing and run only on isolated networks or test accounts.

## Development & Next Steps
- Add a `requirements.txt` to pin dependencies.
- Add unit tests and integration tests for safe behavior.
- Add explicit consent/notice flow if used for training.
- Consider a safer storage mechanism (encrypted, access-controlled) for captured data.

## License
This repository contains no license by default. Add a license file if you intend to share or distribute this project.

