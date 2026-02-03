import os
import json
from datetime import datetime

class GEOSniper:
    def __init__(self, brave_api_key):
        self.api_key = brave_api_key
        self.base_url = "https://api.search.brave.com/res/v1/web/search"

    def search_mentions(self, brand_name, source="reddit.com"):
        query = f'site:{source} "{brand_name}"'
        cmd = f'curl -s -G "https://api.search.brave.com/res/v1/web/search" --data-urlencode "q={query}" -H "X-Subscription-Token: {self.api_key}"'
        
        import subprocess
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            try:
                data = json.loads(result.stdout)
                return data.get("web", {}).get("results", [])
            except:
                return []
        return []

    def audit_brand(self, brand, competitors):
        print(f"🦈 GEO-Sniper v1.0: Iniciando auditoría para {brand}...")
        results = {
            "timestamp": datetime.now().isoformat(),
            "target": brand,
            "analysis": {}
        }
        
        for entity in [brand] + competitors:
            mentions = self.search_mentions(entity)
            results["analysis"][entity] = {
                "mention_count": len(mentions),
                "sources": [m.get("url") for m in mentions]
            }
            
        return results

if __name__ == "__main__":
    # Test rápido con Technocol
    API_KEY = os.getenv("BRAVE_API_KEY")
    sniper = GEOSniper(API_KEY)
    audit = sniper.audit_brand("Technocol", ["SoyAgentia", "ManyChat"])
    print(json.dumps(audit, indent=2))
