import telnetlib
import json
class TelnetManager:
	def __init__(self,config) -> None:
		self.tn = telnetlib.Telnet(config["host"], config["port"])

	def read(self):
		return self.tn.read_until(bytes([0x0D]),timeout=0.1).decode().strip(">")
		
	def write(self, command):
		self.tn.write(bytes(command, 'ascii') + bytes([0x0D]))