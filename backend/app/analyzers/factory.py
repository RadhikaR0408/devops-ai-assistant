from app.routing.classifier import Domain
from app.analyzers.kubernetes import KubernetesAnalyzer

def get_analyzer(domain: Domain):

    if domain == Domain.KUBERNETES:
        return KubernetesAnalyzer()

    return None