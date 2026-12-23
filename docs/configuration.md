# Configuration

The bridge reads `config.yaml` from the folder it is started in. Start from `config.example.yaml`. Restart the bridge after every change.

## Connections

| Key | Meaning |
| --- | --- |
| `ifsei.host`, `ifsei.port` | Address of the IFSEI, normally port 28000 |
| `mqttBroker.host`, `mqttBroker.port` | Address of the MQTT broker, normally port 1883 |
| `mqttBroker.username`, `mqttBroker.password` | MQTT credentials. Both keys must be present. |

## Devices

`devices` is a list with at least one entry.

| Key | Applies to | Required | Meaning |
| --- | --- | --- | --- |
| `type` | all | yes | `dimmer`, `switch` or `blinds` |
| `module` | all | yes | Module number, as addressed by the IFSEI |
| `zone` | `dimmer`, `switch` | yes | Zone number in the module, one digit |
| `zone_open`, `zone_close` | `blinds` | yes | Zones that open and close the blinds |
| `name` | all | no | Name shown in Home Assistant |
| `area` | all | no | Area suggested to Home Assistant |

Write numbers without leading zeros. YAML can read a value such as `010` as a different number.

A zone can be used only once in a module. The bridge refuses to start if it finds a duplicate, an unknown type or a missing required key.

Both `dimmer` and `switch` devices appear in Home Assistant as `light` entities. A `dimmer` also has brightness.

## Blinds

Blinds support is experimental.

The position is always reported as 50%. This is intentional: the bridge gets no position feedback, and a middle value keeps both the open and close controls available in Home Assistant.

The bridge does not stop the blinds by itself. They stop when the Scenario programming turns the zone off or when a `stop` command is sent.

Known problem: when blinds finish closing, the bridge does not recognize the stop reported by the IFSEI, so Home Assistant can keep showing them as closing. Stops after opening are recognized.

## Removing a device

Discovery messages are retained by the broker, so deleting a device from `config.yaml` does not delete it from Home Assistant. Publish an empty retained message to its discovery topic. For module 4, zone 3:

```sh
mosquitto_pub -h BROKER -u USER -P PASSWORD -r -n -t homeassistant/light/4-3/config
```

For blinds, use `homeassistant/cover/MODULE-ZONE_OPEN/config`.
