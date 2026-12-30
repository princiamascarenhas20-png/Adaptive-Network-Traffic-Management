#include "verification_manager.h"

namespace ns3 {

VerificationManager::VerificationManager()
{
}

void
VerificationManager::Initialize()
{
    NS_LOG_UNCOND("Verification Manager initialized.");
}

void
VerificationManager::VerifyRoutingChange()
{
    NS_LOG_UNCOND("Routing verification module is ready.");
}

void
VerificationManager::RollbackRoutingChange()
{
    NS_LOG_UNCOND("Rollback module is ready.");
}

}