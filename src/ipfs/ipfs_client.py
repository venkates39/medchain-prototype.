import ipfshttpclient

class IPFSClient:
    def __init__(self):
        try:
            self.client = ipfshttpclient.connect('/dns/localhost/tcp/5001/http')
        except:
            self.client = None
    
    def upload(self, data: bytes) -> str:
        if self.client:
            res = self.client.add_bytes(data)
            return res['Hash']
        return "QmMockCID123456789"  # Mock for demo