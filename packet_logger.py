from pox.core import core
import pox.openflow.libopenflow_01 as of
from pox.lib.packet import ethernet, ipv4

log = core.getLogger()

class PacketLogger(object):
    def __init__(self, connection):
        self.connection = connection
        connection.addListeners(self)

    def _handle_PacketIn(self, event):
        packet = event.parsed

        if not packet:
            log.warning("Incomplete packet")
            return

        log.info("Packet received")

        ip_packet = packet.find('ipv4')

        if ip_packet:
            log.info(f"IP Packet: {ip_packet.srcip} -> {ip_packet.dstip}, Protocol: {ip_packet.protocol}")
        else:
            log.info("Non-IP packet")

        flow_mod = of.ofp_flow_mod()
        flow_mod.match.in_port = event.port
        flow_mod.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
        self.connection.send(flow_mod)

        packet_out = of.ofp_packet_out()
        packet_out.data = event.ofp
        packet_out.in_port = event.port
        packet_out.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
        self.connection.send(packet_out)


def launch():
    def start_switch(event):
        log.info("Switch connected")
        PacketLogger(event.connection)

    core.openflow.addListenerByName("ConnectionUp", start_switch)
