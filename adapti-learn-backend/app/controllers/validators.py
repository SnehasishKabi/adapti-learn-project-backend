"""
Mermaid diagram validation utilities.
Ensures generated diagrams are safe and well-formed.
"""
import re
from typing import Tuple

# Security limits
MAX_NODES = 30  # Maximum nodes allowed in diagram
MAX_CODE_LENGTH = 10000  # Maximum character length

def validate_and_clean_mermaid(code: str) -> Tuple[bool, str, str]:
    """
    Validate and clean Mermaid flowchart code.
    
    Args:
        code: Raw Mermaid code (possibly with fences)
    
    Returns:
        (is_valid, cleaned_code, error_message)
    """
    if not code or not isinstance(code, str):
        return False, "", "Empty or invalid code received"
    
    # Strip common markdown code fences
    cleaned = code.strip()
    cleaned = re.sub(r'^```mermaid\s*\n?', '', cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r'^```\s*\n?', '', cleaned)
    cleaned = re.sub(r'\n?```\s*$', '', cleaned)
    cleaned = cleaned.strip()
    
    # Check length
    if len(cleaned) > MAX_CODE_LENGTH:
        return False, "", f"Diagram too large (max {MAX_CODE_LENGTH} chars)"
    
    if len(cleaned) < 10:
        return False, "", "Diagram too short or malformed"
    
    # Must start with flowchart TD or LR
    if not re.match(r'^flowchart\s+(TD|LR)\s*\n', cleaned, re.IGNORECASE):
        return False, "", "Must start with 'flowchart TD' or 'flowchart LR'"
    
    # Count nodes (rough estimate: lines with -->)
    node_count = len(re.findall(r'-->', cleaned))
    if node_count > MAX_NODES:
        return False, "", f"Too many nodes (max {MAX_NODES})"
    
    # Basic security: reject obvious script injections
    dangerous_patterns = [
        r'<script', r'javascript:', r'onerror=', r'onclick=',
        r'eval\(', r'document\.', r'window\.'
    ]
    for pattern in dangerous_patterns:
        if re.search(pattern, cleaned, re.IGNORECASE):
            return False, "", "Potentially unsafe content detected"
    
    return True, cleaned, ""


def validate_topic(topic: str) -> Tuple[bool, str]:
    """
    Validate user input topic.
    
    Args:
        topic: User-provided topic string
    
    Returns:
        (is_valid, error_message)
    """
    if not topic or not isinstance(topic, str):
        return False, "Topic is required"
    
    topic = topic.strip()
    
    if len(topic) < 2:
        return False, "Topic too short (min 2 characters)"
    
    if len(topic) > 100:
        return False, "Topic too long (max 100 characters)"
    
    # Basic sanitization - allow letters, numbers, spaces, common punctuation
    if not re.match(r'^[a-zA-Z0-9\s\-_.,()&]+$', topic):
        return False, "Topic contains invalid characters"
    
    return True, ""