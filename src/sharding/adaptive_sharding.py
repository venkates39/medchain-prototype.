import numpy as np

class AdaptiveSharder:
    """ARIMA-based Adaptive EHR Sharding"""
    
    def calculate_shard_size(self, access_freq: int) -> int:
        # Inverse relation: higher freq → smaller shards
        base = 256 * 1024  # 256KB default
        return max(32 * 1024, base // (1 + int(np.log1p(access_freq))))