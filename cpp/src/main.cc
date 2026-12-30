#include "ns3/core-module.h"
#include "ns3/network-module.h"
#include "ns3/internet-module.h"
#include "ns3/point-to-point-module.h"
#include "ns3/applications-module.h"

#include "network_topology.h"
#include "traffic_manager.h"
#include "metrics_collector.h"
#include "verification_manager.h"

#include <iostream>

using namespace ns3;

int
main(int argc, char *argv[])
{
    CommandLine cmd;
    cmd.Parse(argc, argv);

    std::cout << "Adaptive Network Traffic Management" << std::endl;
    std::cout << "Starting ns-3 simulation..." << std::endl;

    NetworkTopology topology;
    topology.CreateTopology();

    TrafficManager traffic;
    traffic.Initialize();
    traffic.AssignFlows();

    MetricsCollector metrics;
    metrics.Initialize();
    metrics.RecordMetrics();

    VerificationManager verification;
    verification.Initialize();

    std::cout << "Initial modules connected successfully." << std::endl;

    return 0;
}