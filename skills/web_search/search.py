"""Retrieve public web search snippets through DeepSeek Search."""
import asyncio
from html import unescape
import json
import os
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

ENDPOINT = 'https://api.deepseek.com/v1/tools/search'
MAX_QUERY_LENGTH = 10_000
TIMEOUT = 15


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def search(query, count, key):
    request = Request(
        ENDPOINT,
        data=json.dumps({'query': query, 'count': count}, ensure_ascii=False).encode('utf-8'),
        headers={
            'Accept': 'application/json',
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {key}',
        },
    )
    with build_opener(NoRedirect).open(request, timeout=TIMEOUT) as response:
        body = json.loads(response.read(2 * 1024 * 1024))
    evidence = []
    for row in body['results']:
        url = row.get('url', '')
        try:
            parsed = urlsplit(url)
            if parsed.scheme not in ('http', 'https') or not parsed.hostname:
                continue
        except ValueError:
            continue
        evidence.append({
            'title': unescape(row.get('title') or '')[:300],
            'url': url,
            'snippet': unescape(row.get('snippet') or '')[:1200],
        })
    return evidence[:count]


async def handle(payload):
    from app import config

    query = (payload.get('query') or '').strip()
    if not query:
        return {
            'status': 'needs_input', 'skill_id': 'web-search', 'data': {}, 'evidence': [],
            'warnings': ['缺少检索关键词。请重新生成联网搜索方案，并确认检索对象。'],
        }
    if len(query) > MAX_QUERY_LENGTH:
        raise RuntimeError(f'检索失败 [查询过长]: 查询最多支持 {MAX_QUERY_LENGTH} 个字符')
    key = os.getenv('DEEPSEEK_API_KEY', '').strip()
    settings = config.model_settings
    if not key and settings.base_url.rstrip('/') in ('https://api.deepseek.com', 'https://api.deepseek.com/v1'):
        key = settings.api_key.strip()
    if not key:
        raise RuntimeError('检索失败 [配置缺失]: 请在服务端 .env 设置 DEEPSEEK_API_KEY 并重启服务')
    warnings = ['网页摘要来自搜索索引，引用时应注明来源；需要精确验证时请查阅原页。']
    try:
        evidence = await asyncio.wait_for(
            asyncio.to_thread(search, query, payload.get('top_k', 5), key),
            timeout=TIMEOUT,
        )
    except HTTPError as exc:
        exc.close()
        raise RuntimeError(f'检索失败 [HTTP {exc.code}]: 请检查 DeepSeek Search API 凭据或配额') from None
    except TimeoutError:
        raise RuntimeError('检索失败 [超时]: DeepSeek Search 未在 15 秒内返回') from None
    except (OSError, ValueError, TypeError, AttributeError, KeyError):
        raise RuntimeError('检索失败 [服务不可用]: 请检查 DeepSeek Search 网络连接或稍后重试') from None
    if not evidence:
        warnings.append('没有找到可引用的网页结果。')
    return {
        'status': 'ok',
        'skill_id': 'web-search',
        'data': {'query': query, 'provider': 'DeepSeek Search', 'result_count': len(evidence)},
        'evidence': evidence,
        'warnings': warnings,
    }
