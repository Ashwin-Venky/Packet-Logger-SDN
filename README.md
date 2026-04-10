# Packet Logger using POX Controller

## Overview
This project implements a simple SDN controller using POX that logs network packets.

## Features
- Logs IP packets
- Detects non-IP packets
- Uses OpenFlow protocol
- Works with Mininet

## How to Run

1. Start POX controller:
./pox.py openflow.of_01 packet_logger

2. Start Mininet:
sudo mn --controller=remote,ip=127.0.0.1,port=6633

3. Test:
pingall
iperf

## Output
Displays packet logs including:
- Source IP
- Destination IP
- Protocol type

## Author
Ashwin
