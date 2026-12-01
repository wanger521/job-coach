"""Read employer-published vacancies from two public job board APIs."""
from hashlib import sha256
from html import unescape
from html.parser import HTMLParser
import json
import re
from urllib.parse import urlsplit
from http.client import HTTPException


class TextOnly(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)


def read_json(client, url):
    rules = client.policy(url)
    if not rules.can_fetch('CareerAtlasDaily/1.0', url):
        raise ValueError('站点 robots.txt 限制访问')
    _, _, data = client.fetch(url, {'Accept': 'application/json'}, max(1.1, rules.crawl_delay('CareerAtlasDaily/1.0') or 0))
    return json.loads(data)


def vacancies(client, source):
    raw = read_json(client, source['apiUrl'])
    if source['adapter'] == 'greenhouse':
        rows = raw['jobs']
        if raw['meta']['total'] != len(rows):
            raise ValueError('雇主列表未读完整')
        for row in rows:
            if row['location']['name'] in source['locations']:
                yield row['absolute_url'], row
    else:
        if not isinstance(raw, list) or len(raw) >= 100:
            raise ValueError('雇主列表未读完整')
        for row in raw:
            location = row['categories']
            if location['location'] in source['locations'] and set(location.get('allLocations') or []) <= set(source['locations']):
                yield row['hostedUrl'], row


def posting(client, source, row, url, today):
    if source['adapter'] == 'greenhouse':
        detail = read_json(client, source['apiUrl'] + '/' + str(int(row['id'])))
        if detail['absolute_url'] != url or detail['location']['name'] not in source['locations']:
            raise ValueError('岗位详情与南京列表不一致')
        html = unescape(detail['content'])
        parts = re.split(r'<[^>]*class="content-(?:intro|conclusion)"[^>]*>', html, flags=re.I)
        # Skip standard company introductions where Greenhouse provides its wrapper.
        body = parts[1].split('</div>', 1)[-1] if len(parts) > 1 and 'content-intro' in html else parts[0]
        parsed = TextOnly()
        parsed.feed(body)
        summary = ' '.join(parsed.parts)
        # The standard corporate overview precedes the actual vacancy on some boards.
        section = re.search(r'\b(?:job (?:responsibilities|description|summary)|key responsibilities|position overview)\s*[:：]?', summary, re.I)
        if section:
            summary = summary[section.end():].strip() or summary
        title = detail['title']
        published = str(detail.get('first_published') or '')[:10]
    else:
        title = row['text']
        summary = row.get('descriptionBodyPlain') or row.get('descriptionPlain') or ''
        published = ''  # Lever's createdAt is not a publication date.
    summary = ' '.join(summary.split())
    return dict(id='notice-' + sha256(url.encode()).hexdigest()[:20], title=title.strip(),
                employer=source['employer'], city=source['city'], roleIds=[], url=url,
                requirement=summary[:239] + ('…' if len(summary) > 239 else ''),
                published=published, checked=today, recordType='notice', sourceId=source['id'],
                activeListing=True, windowVerified=False, applicationStart='', deadline='', closed=False,
                applicationStatus='unknown')


def check_board(client, source, existing, last, limit, stamp):
    records = {r['url']: dict(r) for r in existing}
    for r in records.values():
        if not r.get('delisted'):
            r.update(activeListing=False, availability='stale', applicationStatus='unknown')
    status = {k:source[k] for k in ('id','name','city','kind','url')}
    status.update(status='failed', lastAttempt=stamp, lastSuccess=last.get('lastSuccess',''), discovered=0, verified=0, added=0, errors=[])
    try:
        current = dict(vacancies(client, source))
        for url in current:
            link = urlsplit(url)
            if link.scheme != 'https' or link.netloc != source['postingHost'] or not link.path.startswith(source['postingPath']):
                raise ValueError('岗位原文超出雇主范围')
        status['discovered'] = len(current)
        for url in records.keys() - current.keys():
            records[url].update(activeListing=False, delisted=True, lastAttempt=stamp, availability='unavailable')
        # A reopened record needs fresh verification before it can be shown as live.
        for url in records.keys() & current.keys():
            if records[url].pop('delisted', False):
                records[url]['availability'] = 'stale'
        ordered = sorted(current, key=lambda url: records.get(url, {}).get('lastAttempt', ''))
        for url in ordered[:limit]:
            try:
                data = posting(client, source, current[url], url, stamp[:10])
                data['lastAttempt'] = stamp
                status['added'] += int(url not in records)
                status['verified'] += 1
                records[url] = data
            except (OSError, HTTPException, KeyError, TypeError, ValueError) as exc:
                status['errors'].append(str(exc)[:120] + ' · ' + url)
                if client.paused:
                    break
        status['status'] = 'partial' if status['errors'] else 'ok' if current else 'empty'
        if status['verified'] or not current:
            status['lastSuccess'] = stamp
    except (OSError, HTTPException, KeyError, TypeError, ValueError) as exc:
        status['errors'].append(str(exc)[:160])
    return list(records.values()), status
