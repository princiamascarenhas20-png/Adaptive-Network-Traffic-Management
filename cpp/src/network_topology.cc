#include "network_topology.h"

namespace ns3 {

NetworkTopology::NetworkTopology()
{
}

void
NetworkTopology::CreateTopology()
{
    // Create four nodes: one source and three path nodes
    nodes.Create(4);

    PointToPointHelper p2p;

    // Path A: 10 Mbps, 10 ms
    p2p.SetDeviceAttribute("DataRate", StringValue("10Mbps"));
    p2p.SetChannelAttribute("Delay", StringValue("10ms"));
    pathA = p2p.Install(nodes.Get(0), nodes.Get(1));

    // Path B: 8 Mbps, 20 ms
    p2p.SetDeviceAttribute("DataRate", StringValue("8Mbps"));
    p2p.SetChannelAttribute("Delay", StringValue("20ms"));
    pathB = p2p.Install(nodes.Get(0), nodes.Get(2));

    // Path C: 6 Mbps, 40 ms
    p2p.SetDeviceAttribute("DataRate", StringValue("6Mbps"));
    p2p.SetChannelAttribute("Delay", StringValue("40ms"));
    pathC = p2p.Install(nodes.Get(0), nodes.Get(3));

    NS_LOG_UNCOND("Three network paths created successfully.");
}

NodeContainer
NetworkTopology::GetNodes() const
{
    return nodes;
}

}