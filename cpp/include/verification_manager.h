#ifndef VERIFICATION_MANAGER_H
#define VERIFICATION_MANAGER_H

#include "ns3/core-module.h"

namespace ns3 {

class VerificationManager
{
public:
    VerificationManager();

    void Initialize();
    void VerifyRoutingChange();
    void RollbackRoutingChange();
};

}

#endif