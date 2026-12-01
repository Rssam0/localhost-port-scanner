# Tiny port scanner (localhost only)

Day 7 of my learning log. A small python script that checks which TCP ports are open on `127.0.0.1` - my own machine, and only my own machine. Scanning machines you don't own or have permission for can literally be illegal, so the host is hardcoded on purpose.

## Run it
```
python3 portscan.py          # the common ports
python3 portscan.py 1 1024   # a range, still localhost
```

## What it prints
Example with a throwaway test web server running on port 8000, so something shows up:
```
scanning 127.0.0.1, 20 ports
  open: 8000 (http-alt)
done
```
(the name in brackets comes from the OS's service list, so on some machines it just says `?`)

On a normal home machine you mostly get `done` and nothing else - and that's a good sign, it means nothing is listening.

## How it works
- `socket.connect_ex` tries a TCP connection, returns 0 when it succeeds
- a short timeout (0.3s) so a port that drops packets doesn't hang the whole scan
- `getservbyport` guesses the service name from the port number

## What I learned
- an "open port" just means something accepted the connection - the same handshake from day 3
- closed and filtered feel different: refused answers instantly, dropped makes you wait for the timeout. that's why big scans are slow
- nmap is the real tool for this, but writing my own taught me sockets
- the legal line is permission. security people scan machines all day - with permission, in scope

## Interview answer I'd give
"A port scan tries to connect and sees which ports accept. open means something is listening, refused means closed, no answer usually means a firewall dropped it. I only scan what I own or have permission for - unauthorized scanning is illegal."

Not covered: SYN scanning (needs raw sockets and admin), UDP scanning, grabbing banners to identify versions.
