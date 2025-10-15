Part D: XSS Vulnerability Discovery and Mitigation
What I Sent
I submitted the following malicious input to the /vulnerable_echo endpoint:
html<script>alert(1)</script>
What Happened in the Browser
The browser executed the JavaScript code, displaying an alert box with the number "1". This demonstrated that arbitrary JavaScript code could be injected and executed in the context of the web application.
Why the Server Was Vulnerable
The server was vulnerable due to Reflected Cross-Site Scripting (XSS). The original code directly inserted user input into the HTML response without any sanitization:
pythonhtml = f"<h2>Hello {name}</h2>"
When the user input contained <script> tags, the browser interpreted them as legitimate JavaScript code rather than plain text. This allowed an attacker to:

Execute arbitrary JavaScript in the victim's browser
Steal session cookies or tokens
Perform actions on behalf of the user
Redirect users to malicious sites
Modify page content

Mitigations Applied
1. Input Escaping:
Changed the vulnerable line to use markupsafe.escape():
pythonhtml = f"<h2>Hello {escape(name)}</h2>"
This converts special HTML characters into their safe equivalents:

< becomes &lt;
> becomes &gt;
& becomes &amp;
" becomes &quot;
' becomes &#x27;

Now <script>alert(1)</script> is rendered as plain text rather than executed.
2. Content Security Policy (CSP):
Added a CSP header to the response:
python"Content-Security-Policy": "default-src 'self'; script-src 'self'"
This policy:

Only allows resources from the same origin ('self')
Blocks inline scripts entirely
Provides defense-in-depth even if escaping fails


Output:
====================== test session starts ======================
platform linux -- Python 3.10.12, pytest-7.4.2, pluggy-1.6.0 -- /home/dhyan/procedures-lab/venv/bin/python3
cachedir: .pytest_cache
rootdir: /home/dhyan/procedures-lab
configfile: pytest.ini
collected 8 items                                               

tests/test_endpoints.py::test_add_endpoint PASSED         [ 12%]
tests/test_endpoints.py::test_fib_endpoint PASSED         [ 25%]
tests/test_endpoints.py::test_item_crud PASSED            [ 37%]
tests/test_endpoints.py::test_vulnerable_echo_reflection SKIPPED [ 50%]
tests/test_endpoints.py::test_vulnerable_echo_fixed PASSED [ 62%]
tests/test_utils.py::test_add_simple PASSED               [ 75%]
tests/test_utils.py::test_fib_basic PASSED                [ 87%]
tests/test_utils.py::test_db_crud PASSED                  [100%]

================= 7 passed, 1 skipped in 0.04s ==================