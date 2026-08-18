#Mission Control Command Stream Parser
print("=== SATELLITE GROUND STATION FIREWALL ===")
rawcom = input("Enter Command Stream: ").strip().upper()

dash = rawcom.count("-")
start = rawcom.find("SECURE-")
if "SECURE-" not in rawcom:
    print("SECURITY ALERT: Corrupted or unencrypted stream!")
    exit()
elif start != 0:
    print("SECURITY ALERT: Corrupted or unencrypted stream!")
    exit()
elif dash != 5:
    print("SECURITY ALERT: Corrupted or unencrypted stream!")
    exit()

rawcom = rawcom.replace("SECURE-", "")


dash1 = rawcom.find("-")
sat = rawcom[0:dash1]

dash2 = rawcom.find("-", dash1 + 1)
command = rawcom[dash1+1:dash2:]

dash3 = rawcom.find("-", dash2 + 1)
powerreq = rawcom[dash2+1:dash3]
if not powerreq.isdigit():
    print("ERROR: Invalid power value!")
    exit()
powerreq = int(powerreq)

dash4 = rawcom.find("-", dash3 + 1)
clearance = rawcom[dash3+1:dash4]
if clearance not in ("A", "B", "S"):
    print("ERROR: Unauthorized clearance code!")
    exit()
if clearance == "A":
    level = "TOP SECRET"
elif clearance == "B":
    level = "RESTRICTED"
else:
    level = "STANDARD"

systemcheck = rawcom[dash4+1:]
if systemcheck not in ("OK", "READY"):
    print("ERROR: Systems not ready!")
    exit()

under = rawcom.find("_")
rawcom = rawcom.replace(rawcom[0:under+1], "")
rawcom = rawcom.replace("_", " ")
print(rawcom)

print("=== COMMAND AUTHORIZED ===")
print(f"Satellite ID: {sat}")
print(f"Command: {command.title()}")
print(f"Power Level: {powerreq}%")
print(f"Clearance: {level} (Level {clearance})")
print("Priority: HIGH PRIORITY" if level == "TOP SECRET" or powerreq > 80 else "Priority: NORMAL PRIORITY" )
print("Status: EXECUTING")