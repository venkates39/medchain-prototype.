import sys
from crypto.dab_pre import DAB_PRE
from ipfs.ipfs_client import IPFSClient
from sharding.adaptive_sharding import AdaptiveSharder

def main():
    print("🚀 MedChain Prototype Started")
    
    # Demo
    dab = DAB_PRE()
    encrypted = dab.encrypt("Sample EHR data for patient 123")
    print("Encrypted:", str(encrypted[:100]) + "...")
    
    ipfs = IPFSClient()
    cid = ipfs.upload(encrypted)
    print("IPFS CID:", cid)
    
    sharder = AdaptiveSharder()
    shard_size = sharder.calculate_shard_size(150)  # high frequency
    print("Adaptive shard size:", shard_size, "bytes")
    
    print("✅ MedChain demo completed successfully!")

if __name__ == "__main__":
    main()