from mqtt import MqttManager
from telnetManager import TelnetManager
from module import *
import json
import time

class Manager:
	def __init__(self, modules:Module,config) -> None:
		self.modules : dict[int,Module] = {module.id: module for module in modules}
		self.modIds = [module.id for module in modules]
		self.mqtt = MqttManager(self.on_message,config["mqttBroker"])
		self.telnet = TelnetManager(config["ifsei"])
		self.telnet.write("$MON6")
		self.update_status = False
		self.update_status_i = 0
		for modId in self.modules:
			module = self.modules[modId]
			for zone in module.zones.values():
				#publish home assistant auto discovery light json mode unique id = modId+zone
				#subscribe to modId+zone
				zone_n = zone.id
				if isinstance(zone, BlindsZone):
					module_config = {
						"name": zone.name if zone.name is not None else f"Blinds {modId} {zone_n}",
						"command_topic": f"ifsei/{modId}-{zone_n}/set",
						"state_topic": f"ifsei/{modId}-{zone_n}/state",
						"position_topic": f"ifsei/{modId}-{zone_n}/position",
						"payload_open": "open",
						"payload_close": "close",
						"payload_stop": "stop",
						"state_stopped": "stopped",
						"state_opening": "opening",
						"state_closing": "closing",
						"optimistic": False,
						"unique_id":f"blinds-{modId}-{zone_n}",
						"qos": 2,
						"device": {
							"identifiers": f"blinds-{modId}-{zone_n}",
							"name": "Blinds Device" ,
							"model": "Blinds Channel",
							"manufacturer": "Blinds"
						}
					}
					if zone.area is not None:
						module_config["device"]["suggested_area"] = zone.area
					self.mqtt.publish(f"homeassistant/cover/{modId}-{zone_n}/config", module_config)
					self.mqtt.publish(f"ifsei/{modId}-{zone_n}/position", 50)
					self.mqtt.subscribe(f"ifsei/{modId}-{zone_n}/set")
					continue

				module_config = {
					"schema": "json",
					"name": zone.name if zone.name is not None else f"Scenario {modId} {zone_n}",
					"state_topic": f"ifsei/{modId}-{zone_n}/state",
					"command_topic": f"ifsei/{modId}-{zone_n}/set",
					"unique_id":f"scenario-{modId}-{zone_n}",
					"qos": 2,
					"device": {
						"identifiers": f"scenario-{modId}-{zone_n}",
						"name": "Scenario Device" ,
						"model": "Switch Channel",
						"manufacturer": "Scenario"
					}
				}
				if zone.area is not None:
						module_config["device"]["suggested_area"] = zone.area
				#check if zone is dimmable and set brightness to true and brightness_scale to 63
				if isinstance(zone, DimmerZone):
					module_config["brightness"] = True
					module_config["brightness_scale"] = 63
					module_config["device"]["model"] = "Dimmer Channel"
				
				self.mqtt.publish(f"homeassistant/light/{modId}-{zone_n}/config", module_config)
				self.mqtt.subscribe(f"ifsei/{modId}-{zone_n}/set")
				


	def loop(self):
		self.mqtt.loop()
		msg = self.telnet.read()
		# if msg is not None and len(msg) > 0:
		# 	print(msg)
		if msg is not None and msg.startswith("*D") and "z" in msg.lower():
			module = int(msg[2:4])
			if module not in self.modules:
				return
			
			zones_data = self.modules[module].process_telnet_msg(msg)
			for zone in zones_data:
				self.mqtt.publish(f"ifsei/{module}-{zone}/state", self.modules[module].zones[zone].state)
		else:
			if not self.update_status:
				curId = self.modIds[self.update_status_i]
				self.telnet.write(f"$D{curId:02d}ST")
				self.update_status_i += 1
				if self.update_status_i >= len(self.modIds):
					self.update_status= True
					self.update_status_i = 0
					self.last_update_status = time.time()
			else:
				# We're in "waiting" mode: after 10 minutes, start a new sweep
				now = time.time()
				if self.last_update_status is None:
					self.last_update_status = now  # safety init

				if (now - self.last_update_status) >= 600:  # 10 minutes
					print("Updating status")
					self.update_status = False  # triggers a new sweep next iteration			
		
	def on_message(self, msg):
		if msg.topic.startswith("ifsei/"):
			module, zone = [int(n) for n in msg.topic.split("/")[1].split("-")]
			telnet_msg = self.modules[module].process_mqtt_msg(msg.payload.decode(), zone)
			if telnet_msg != "":
				self.telnet.write(telnet_msg)
			if msg.topic.endswith("state"):
				self.mqtt.client.unsubscribe(msg.topic)
			
			self.mqtt.publish(f"ifsei/{module}-{zone}/state", self.modules[module].zones[zone].state)
			
		