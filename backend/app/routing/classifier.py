from enum import Enum


class Domain(str, Enum):
    KUBERNETES = "kubernetes"
    DOCKER = "docker"
    TERRAFORM = "terraform"
    JENKINS = "jenkins"
    AWS = "aws"
    GENERAL = "general"


KEYWORDS = {
    Domain.KUBERNETES: [
        "pod",
        "deployment",
        "daemonset",
        "service",
        "ingress",
        "kubectl",
        "kubernetes",
        "crashloopbackoff",
        "imagepullbackoff",
    ],
    Domain.DOCKER: [
        "docker",
        "dockerfile",
        "container",
        "image",
        "docker compose",
    ],
    Domain.TERRAFORM: [
        "terraform",
        "tfstate",
        "provider",
        "module",
        "plan",
        "apply",
    ],
    Domain.JENKINS: [
        "jenkins",
        "pipeline",
        "jenkinsfile",
        "agent",
    ],
    Domain.AWS: [
        "ec2",
        "s3",
        "iam",
        "vpc",
        "lambda",
        "cloudformation",
    ],
}


def classify_query(query: str) -> Domain:
    query = query.lower()

    for domain, keywords in KEYWORDS.items():
        if any(keyword in query for keyword in keywords):
            return domain

    return Domain.GENERAL