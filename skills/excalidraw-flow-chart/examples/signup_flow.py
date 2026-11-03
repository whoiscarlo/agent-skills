# A made-up signup flow that uses every feature once.
# Build it: scripts/build_chart.sh examples/signup_flow.py examples/signup_flow.excalidraw.md

add_legend("signup: one new user signing up", [
    "A made-up example. Read top to bottom.",
    "Colours: blue = code step, purple = paid call, green = database,",
    "light green = a table written, yellow = decision, red = stops.",
])

main = Column(0, 0, 820)
main.step("handleSignup\nthe form posts an email and a password")
main.step("Is the email new?", "decision")
main.side("Stop: show 'that email already has an account'\nnothing is saved", "stop", label="no")
main.step("hashPassword\nbcrypt, cost 12. Example: 'hunter2' becomes\n'$2b$12$...', 60 characters long", label="yes")
main.step("createUser\nsaves the user and their first login session")
main.writes([
    "public.user\nemail, password hash, created_at",
    "public.session\nuser id, token, expires in 30 days",
])
send = main.step("sendWelcomeEmail\none paid call to the email service, about $0.001", "paid")
sent = main.step("Email sent?", "decision")
loop_back(sent, send, -60, label="no: retry,\nup to 3 times")
main.step("Done: show the dashboard\nthe user is logged in, even if the email failed", label="yes")
