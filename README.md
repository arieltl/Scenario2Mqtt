# Scenario2Mqtt

[Português](README.pt-BR.md)

A bridge between the Scenario Classic home automation line, through its IFSEI network interface, and MQTT. It is built for Home Assistant: lights configured in the bridge appear there through MQTT discovery.

Scenario is a Brazilian home automation manufacturer with a closed ecosystem. This is an unofficial project, not affiliated with or endorsed by Scenario.

## What it does

- Controls dimmers and on/off zones from Home Assistant or any MQTT client.
- Reports changes made elsewhere, such as on wall keypads, by listening to the IFSEI.
- Requests the status of every configured module at startup and about every 10 minutes.
- Has experimental support for blinds, with [some limitations](docs/configuration.md#blinds).

## Requirements

- An IFSEI reachable over the network (the bridge connects over telnet, normally on port 28000)
- An MQTT broker, such as Mosquitto
- Python 3.9 to 3.12. Python 3.13 removed `telnetlib`, which the bridge uses. It has been run on Python 3.11.
- For Home Assistant, the MQTT integration with discovery enabled and the default `homeassistant` prefix

## Installation

```sh
git clone https://github.com/arieltl/Scenario2Mqtt.git
cd Scenario2Mqtt
python3 -m venv venv
venv/bin/pip install -r requirements.txt
cp config.example.yaml config.yaml
```

Edit `config.yaml` with your addresses, MQTT credentials and devices, then start the bridge from the project folder:

```sh
venv/bin/python main.py
```

See [Configuration](docs/configuration.md) for every option and [Running as a service](docs/service.md) to start it at boot.

## Known limitations

- The bridge does not reconnect after losing the MQTT connection. The sample systemd service works around this with a daily restart.
- If the IFSEI closes the connection, the process exits and relies on systemd to restart it.
- Devices removed from `config.yaml` stay in Home Assistant until their [retained discovery message is cleared](docs/configuration.md#removing-a-device).
- Neither the telnet nor the MQTT connection is encrypted. Keep both on a trusted network.

## Documentation

- [Configuration](docs/configuration.md)
- [Running as a service](docs/service.md)
- [MQTT topics and IFSEI protocol](docs/protocol.md)

## License

[MIT](LICENSE)
