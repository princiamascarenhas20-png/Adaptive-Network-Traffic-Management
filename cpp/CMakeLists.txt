include_directories(${CMAKE_CURRENT_SOURCE_DIR}/include)

build_exec(
    EXECNAME adaptive-network-traffic
    SOURCE_FILES
        src/main.cc
        src/network_topology.cc
        src/traffic_manager.cc
        src/metrics_collector.cc
        src/verification_manager.cc
    LIBRARIES_TO_LINK
        "${ns3-libs}"
        "${ns3-contrib-libs}"
    EXECUTABLE_DIRECTORY_PATH
        ${CMAKE_OUTPUT_DIRECTORY}/scratch/adaptive-network-traffic
)
