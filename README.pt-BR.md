# Scenario2Mqtt

[English](README.md)

Ponte entre a linha de automação residencial Scenario Classic, por meio da interface de rede IFSEI, e MQTT. Foi feita para o Home Assistant: as luzes configuradas aparecem nele por descoberta MQTT.

Projeto não oficial, sem vínculo com a Scenario.

## O que faz

- Controla zonas dimerizáveis e liga/desliga pelo Home Assistant ou por qualquer cliente MQTT.
- Informa mudanças feitas em outros lugares, como nos teclados de parede.
- Consulta o estado dos módulos configurados ao iniciar e a cada 10 minutos, aproximadamente.
- Tem suporte experimental a persianas, com [algumas limitações](docs/configuration.md#blinds).

## Requisitos

- IFSEI acessível pela rede (normalmente na porta 28000)
- Um broker MQTT, como o Mosquitto
- Python 3.9 a 3.12 (o Python 3.13 removeu o módulo `telnetlib`)
- Para o Home Assistant, a integração MQTT com descoberta ativada

## Instalação

```sh
git clone https://github.com/arieltl/Scenario2Mqtt.git
cd Scenario2Mqtt
python3 -m venv venv
venv/bin/pip install -r requirements.txt
cp config.example.yaml config.yaml
```

Edite o `config.yaml` com seus endereços, credenciais MQTT e dispositivos. Depois, inicie na pasta do projeto:

```sh
venv/bin/python main.py
```

O restante da documentação está em inglês: [configuração](docs/configuration.md), [execução como serviço](docs/service.md) e [tópicos MQTT e protocolo](docs/protocol.md). Veja também as [limitações conhecidas](README.md#known-limitations).

## Licença

[MIT](LICENSE)
