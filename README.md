# MedChain Prototype Implementation

**Privacy-Preserving Framework for Scalable Electronic Health Record Sharing on Blockchain + IPFS**

Implementation based on the research paper "MedChain: A Privacy-Preserving Framework..."

## Features
- Dynamic Attribute-Based Proxy Re-Encryption (DAB-PRE)
- Zero-Knowledge Policy Verification (ZK-PV) stub
- Adaptive EHR Sharding with ARIMA
- Layered Revocation Cascade (LRC)
- IPFS + Blockchain integration (Hyperledger Besu compatible)

## Quick Start
```bash
pip install -r requirements.txt
ipfs daemon &  # Start local IPFS
python src/main.py
```

## Structure
See `docs/IMPLEMENTATION_NOTES.md` for details.

## License
Research Prototype - MIT
