#!/usr/bin/env python3
import re
import os

_COMMON_PATHS = [
    (r'/home/rbtest0034/test/', '/home/user/project/'),
    (r'/home/rbtest0034/ai_agent/', '/home/user/data/'),
    (r'/home/rbtest0034/', '/home/user/'),
]

def _apply(content, replacements):
    for pattern, replacement in replacements:
        content = re.sub(pattern, replacement, content)
    return content

def sanitize_cc_request(content):
    replacements = [
        (r'sk-ant-oat01-[A-Za-z0-9-]+', '[REDACTED_ANTHROPIC_API_KEY]'),
        (r'X-Claude-Code-Session-Id: [a-f0-9-]+', 'X-Claude-Code-Session-Id: [REDACTED_SESSION_ID]'),
        (r'x-client-request-id: [a-f0-9-]+', 'x-client-request-id: [REDACTED_REQUEST_ID]'),
        (r'anthropic-organization-id: [a-f0-9-]+', 'anthropic-organization-id: [REDACTED_ORG_ID]'),
        (r'request-id: req_[A-Za-z0-9]+', 'request-id: [REDACTED_REQ_ID]'),
        (r'traceresponse: [0-9a-f-]+', 'traceresponse: [REDACTED_TRACE_ID]'),
        (r'set-cookie: [^\n]+', 'set-cookie: [REDACTED_COOKIE]'),
        (r'cf-ray: [a-f0-9]+-[A-Z]+', 'cf-ray: [REDACTED_CF_RAY]'),
        (r'"id"\s*:\s*"msg_[A-Za-z0-9]+"', '"id":"[REDACTED_MSG_ID]"'),
        (r'"previous_message_id"\s*:\s*"msg_[A-Za-z0-9]+"', '"previous_message_id":"[REDACTED_MSG_ID]"'),
        (r'"account_uuid"\s*:\s*"[0-9a-f-]+"', '"account_uuid":"[REDACTED_UUID]"'),
        (r'"id"\s*:\s*"toolu[A-Za-z0-9_]+"', '"id":"[REDACTED_TOOL_ID]"'),
        (r'"tool_use_id"\s*:\s*"toolu[A-Za-z0-9_]+"', '"tool_use_id":"[REDACTED_TOOL_ID]"'),
        (r'msg_[A-Za-z0-9]+', '[REDACTED_MSG_ID]'),
        (r'ses_[A-Za-z0-9]+', '[REDACTED_SESSION_ID]'),
        (r'toolu[A-Za-z0-9_]+', '[REDACTED_TOOL_ID]'),
        (r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}', '[REDACTED_UUID]'),
        (r'/home/rbtest0034/test/cc_test/', '/home/user/project/'),
    ] + _COMMON_PATHS
    return _apply(content, replacements)

def sanitize_opencode_request(content):
    replacements = [
        (r'x-opencode-request: msg_[A-Za-z0-9]+', 'x-opencode-request: [REDACTED_REQUEST_ID]'),
        (r'x-opencode-session: ses_[A-Za-z0-9]+', 'x-opencode-session: [REDACTED_SESSION_ID]'),
        (r'"id"\s*:\s*"[0-9a-f-]{8}-[0-9a-f-]{4}-[0-9a-f-]{4}-[0-9a-f-]{4}-[0-9a-f-]{12}"', '"id":"[REDACTED_CHUNK_ID]"'),
        (r'CF-RAY: [a-f0-9]+-[A-Z]+', 'CF-RAY: [REDACTED_CF_RAY]'),
        (r'msg_[A-Za-z0-9]+', '[REDACTED_MSG_ID]'),
        (r'ses_[A-Za-z0-9]+', '[REDACTED_SESSION_ID]'),
        (r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}', '[REDACTED_UUID]'),
        (r'/home/rbtest0034/test/bsc_str_lib-master/', '/home/user/project/'),
    ] + _COMMON_PATHS
    return _apply(content, replacements)

_CC_FILES = [
    'cc.req', 'cc.formatted.txt', 'cc.req.md', 'cc.req.raw.md',
    'cc.zh.formatted.txt',
]
_OPENCODE_FILES = [
    'opencode.req', 'opencode-req-extracted.yaml', 'opencode.curl',
    'opencode.formatted.txt', 'opencode.httpei', 'opencode.req.分析.md',
    'opencode.zh.formatted.txt', 'opencode_wo_omo.req',
]
_INPLACE_CC = [
    'cc-req.json', 'cc-req.yaml',
    'claude-vs-opencode-skill-assembly-analysis.md',
]
_INPLACE_OPENCODE = [
    'opencode-req.json', 'opencode-req-roundtrip.yaml',
]

def _sanitize_file(base_dir, filename, sanitize_fn, in_place=False):
    src = os.path.join(base_dir, filename)
    if not os.path.exists(src):
        return
    with open(src, 'r', errors='replace') as f:
        content = f.read()
    content = sanitize_fn(content)
    dst = src if in_place else os.path.join(base_dir, f'{filename}.sanitized')
    with open(dst, 'w') as f:
        f.write(content)
    label = 'In-place' if in_place else 'Sanitized'
    print(f"{label}: {dst}")

def main():
    base_dir = '/home/rbtest0034/ai_agent'
    for f in _CC_FILES:
        _sanitize_file(base_dir, f, sanitize_cc_request)
    for f in _OPENCODE_FILES:
        _sanitize_file(base_dir, f, sanitize_opencode_request)
    for f in _INPLACE_CC:
        _sanitize_file(base_dir, f, sanitize_cc_request, in_place=True)
    for f in _INPLACE_OPENCODE:
        _sanitize_file(base_dir, f, sanitize_opencode_request, in_place=True)

if __name__ == '__main__':
    main()
