sessionOptions = blpapi.SessionOptions()
sessionOptions.setServerHost("localhost")
sessionOptions.setServerPort(8194)

session = blpapi.Session(sessionOptions)

if not session.start():
    print("Failed to start session.")
    return

