from app.analyzers.base import BaseAnalyzer

class KubernetesAnalyzer(BaseAnalyzer):

    def analyze(self, text: str):

        return {
            "domain": "kubernetes",
            "query": f"""
Explain this Kubernetes error.

{text}

Provide:
- Root Cause
- Explanation
- Possible Fixes
- Verification Commands
"""
        }