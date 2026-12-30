#ifndef NETWORK_TOPOLOGY_H
#define NETWORK_TOPOLOGY_H

#include "ns3/core-module.h"
#include "ns3/network-module.h"
#include "ns3/internet-module.h"
#include "ns3/point-to-point-module.h"

namespace ns3 {

class NetworkTopology
{
public:
    NetworkTopology();

    void CreateTopology();

    NodeContainer GetNodes() const;

private:
    NodeContainer nodes;

    NetDeviceContainer pathA;
    NetDeviceContainer pathB;
    NetDeviceContainer pathC;
};

}

#endif