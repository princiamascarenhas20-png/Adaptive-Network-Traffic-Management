#include "metrics_collector.h"

namespace ns3 {

MetricsCollector::MetricsCollector()
    : simulationTime(100.0)
{
}

void
MetricsCollector::Initialize()
{
    NS_LOG_UNCOND("Metrics Collector initialized.");
    NS_LOG_UNCOND("Simulation time: " << simulationTime << " seconds");
}

void
MetricsCollector::RecordMetrics()
{
    NS_LOG_UNCOND("Metrics recording module is ready.");
}

}