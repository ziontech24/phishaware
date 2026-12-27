from fastapi import APIRouter

from app.schemas.url import URLAnalysisRequest
from app.schemas.detection import DetectionResponse
from app.services.url_analyzer import analyze_url


router = APIRouter()


@router.post(
    "/analyze/url",
    response_model=DetectionResponse,
    summary="Analyze a suspicious URL",
    description="""
    Analyzes a submitted URL for potentially suspicious characteristics.

    The analyzer checks for:
    - IP addresses used as website hosts.
    - Unencrypted HTTP connections.
    - Known URL shortening services.
    - Sensitive keywords in the URL.

    The analyzer examines the URL text only. It does not visit the
    website or verify its ownership, reputation, or actual safety.

    A result of `no_obvious_threat_detected` does not guarantee
    that a website is safe.
    """,
    response_description="Structured URL analysis results.",
    responses={
        200: {
            "description": "URL analysis completed successfully.",
            "content": {
            "application/json": {
                "example": {
                    "analysis_type": "url",
                    "status": "suspicious",
                    "summary": (
                        "This URL has suspicious characteristics "
                        "that require caution."
                    ),
                    "findings": [
                        {
                            "id": "URL001",
                            "category": "IP address",
                            "title": "Website uses an IP address",
                            "description": (
                                "The website is accessed using an IP "
                                "address instead of a domain name."
                            ),
                            "evidence": "192.168.1.10",
                            "severity": "medium"
                        }
                    ],
                    "recommendations": [
                        {
                            "title": "Avoid entering personal information",
                            "description": (
                                "Do not enter passwords or financial "
                                "information until the website is verified."
                            ),
                            "priority": "high"
                        }
                    ],
                    "limitations": [
                        "The analyzer examines URL text only.",
                        "The website was not visited or verified."
                    ]
                }
            }
        }
    },
    422: {
        "description": (
            "The request contains invalid input, such as a missing "
            "URL or a URL exceeding the maximum allowed length."
        )
    }
}
)
def analyze_url_endpoint(request: URLAnalysisRequest):
    """
    Analyze a URL and return its detection results.
    """
    return analyze_url(request.url)