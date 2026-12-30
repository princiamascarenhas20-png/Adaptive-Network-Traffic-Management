#include "traffic_manager.h"

namespace ns3 {

TrafficManager::TrafficManager()
    : totalFlows(20),
      timeCriticalFlows(4),
      normalFlows(16)
{
}

void
TrafficManager::Initialize()
{
    NS_LOG_UNCOND("Traffic Manager initialized.");
    NS_LOG_UNCOND("Total flows: " << totalFlows);
    NS_LOG_UNCOND("Time-critical flows: " << timeCriticalFlows);
    NS_LOG_UNCOND("Normal flows: " << normalFlows);
}

void
TrafficManager::AssignFlows()
{
    NS_LOG_UNCOND("Flow assignment module is ready.");
}

}