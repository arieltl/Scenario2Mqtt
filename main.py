from manager import Manager
import sys
import yaml
from module import Module, SwitchZone, DimmerZone, BlindsZone

types = {"switch","dimmer","blinds"}

def pre_process_config(config):

	pre_config = dict()
	if "devices" not in config:
		raise Exception("No devices in config")
	for device in config["devices"]:
		if "type" not in device:
			raise Exception(f"No type for device \n {device}")
		if "module" not in device:
			raise Exception(f"No module for device \n {device}")
		if device["type"] not in types:
			raise Exception(f"Unknown type for device \n {device}")
		if device["type"]!="blinds":
			if "zone" not in device:
				raise Exception(f"No zone for device \n {device}")
			zones =[ device["zone"]]
		else:
			if "zone_open" not in device or "zone_close" not in device:
				raise Exception(f"No zone_open or zone_close for device \n {device}")
			zones = [device["zone_open"],device["zone_close"]]
		module_pre_config = pre_config.get(device["module"],dict())
		pre_config[device["module"]] = module_pre_config
		if any([zone in module_pre_config for zone in zones]):
			raise Exception(f"Zone already in module \n {device}")
		module_pre_config[zones[0]] = device
		for zone in zones[1:]:
			module_pre_config[zone] = None

	return pre_config

def instantiate_module(module,module_config)->Module:
	devices = []
	for device in module_config.values():
		if device is None:
			continue
		if device["type"]=="switch":
			devices.append(SwitchZone(device["zone"],device.get("name",None),device.get("area",None)))
		elif device["type"]=="dimmer":
			devices.append(DimmerZone(device["zone"],device.get("name",None),device.get("area",None)))
		elif device["type"]=="blinds":
			devices.append(BlindsZone(device["zone_open"],device["zone_close"],device.get("name",None),device.get("area",None)))
	return Module(module,devices)

def process_config(pre_config):
	return [instantiate_module(module,module_config) for module,module_config in pre_config.items() if module_config is not None]

if __name__ == "__main__":
	try:
		with open("config.yaml") as f:
			config = yaml.safe_load(f)
	except FileNotFoundError:
		sys.exit("config.yaml not found. Copy config.example.yaml to config.yaml and edit it.")
	pre_config = pre_process_config(config)
	modules = process_config(pre_config)
	manager = Manager(modules,config)
	while True:
		manager.loop()
