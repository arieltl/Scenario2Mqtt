# MQTT topics and IFSEI protocol

## MQTT topics

`M` is the module and `Z` the zone, without leading zeros. For blinds, `Z` is `zone_open`. The bridge publishes with QoS 2 and the retain flag.

| Topic | Direction | Payload |
| --- | --- | --- |
| `homeassistant/light/M-Z/config` | from bridge | Discovery for dimmers and switches |
| `homeassistant/cover/M-Z/config` | from bridge | Discovery for blinds |
| `ifsei/M-Z/state` | from bridge | Current state |
| `ifsei/M-Z/set` | to bridge | Command |
| `ifsei/M-Z/position` | from bridge | Blinds only, always `50` |

Lights use the Home Assistant JSON schema, with brightness from 0 to 63:

```json
{"state": "ON", "brightness": 40}
```

Switches use only `state`. A dimmer turned on from zero without a brightness goes to 63. Blinds accept `open`, `close` and `stop`, and report `opening`, `closing` or `stopped`.

## IFSEI messages

This describes only the messages the bridge uses. It is not official documentation, and the protocol has more commands than these. Commands are ASCII text ending in a carriage return (`0x0D`).

| Message | Direction | Meaning in the bridge |
| --- | --- | --- |
| `$MON6` | to IFSEI | Sent once after connecting, to receive status changes |
| `$D04ST` | to IFSEI | Request the status of module 4 |
| `$D04Z363T1` | to IFSEI | Set module 4, zone 3 to level 63 |
| `*D04Z363` | from IFSEI | Module 4, zone 3 is at level 63 |

Module numbers have two digits, zones one digit and levels two digits, from `00` (off) to `63` (full). A message can hold several zones: `*D04Z100Z263`. The bridge always sends `T1` at the end of a level command.
