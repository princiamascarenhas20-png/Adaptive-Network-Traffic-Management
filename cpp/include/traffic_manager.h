#ifndef TRAFFIC_MANAGER_H
#define TRAFFIC_MANAGER_H

#include "ns3/core-module.h"
#include "ns3/network-module.h"

namespace ns3 {

class TrafficManager
{
public:
    TrafficManager();

    void Initialize();
    void AssignFlows();

private:
    uint32_t totalFlows;
    uint32_t timeCriticalFlows;
    uint32_t normalFlows;
};

}

#endif