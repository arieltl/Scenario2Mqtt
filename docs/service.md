# Running as a service

`systemd/scenario2mqtt.service` is a sample unit. It assumes the project is in `/opt/Scenario2Mqtt`, with a virtual environment in `venv`, and runs as a user named `scenario`. Edit the user and paths if yours differ.

```sh
sudo cp systemd/scenario2mqtt.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now scenario2mqtt
journalctl -u scenario2mqtt -f
```

`Connected with result code 0` in the log means that the MQTT connection worked.

- `WorkingDirectory` must be the folder that contains `config.yaml`.
- The service user must be able to read `config.yaml`. The file holds your MQTT password, so do not make it readable by everyone.
- `RuntimeMaxSec=24h` restarts the bridge daily, because it does not reconnect to MQTT by itself.

The service runs the files in its folder, and it restarts daily. Do development in a separate clone or `git worktree`, or unfinished changes can go live.
