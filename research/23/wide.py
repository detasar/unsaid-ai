"""Transfer subset fixed by language, control type and case ID."""
from protocol import *
def common(bank):
    return [min((x for x in bank if x['control']==g),key=lambda x:(x['lang']!=lang,x['id']))for g,lang in zip(TYPES,['en','tr','en','tr'])]
def configurations(models):
    return [(m,e)for m in models for e in (['default']if m.startswith('gpt-4')else ['high'] if m.endswith('-pro') else ['low','high'] if m in MAIN else ['low'])]
