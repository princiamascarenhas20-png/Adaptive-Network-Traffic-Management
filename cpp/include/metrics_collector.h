#ifndef METRICS_COLLECTOR_H
#define METRICS_COLLECTOR_H

#include "ns3/core-module.h"

namespace ns3 {

class MetricsCollector
{
public:
    MetricsCollector();

    void Initialize();
    void RecordMetrics();

private:
    double simulationTime;
};

}

#endif