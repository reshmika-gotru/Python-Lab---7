# ClientLauncher.py
from tkinter import Tk
from Client import Client
import sys

if len(sys.argv) != 5:
    print("Usage: python ClientLauncher.py <server_address> <server_port> <rtp_port> <video_file>")
    sys.exit(1)

serverAddr = sys.argv[1]
serverPort = sys.argv[2]
rtpPort    = sys.argv[3]
fileName   = sys.argv[4]

# Create GUI window
root = Tk()
root.title("RTSP Video Client")

# Create client object
Client(root, serverAddr, serverPort, rtpPort, fileName)

# Run Tkinter loop
root.mainloop()
