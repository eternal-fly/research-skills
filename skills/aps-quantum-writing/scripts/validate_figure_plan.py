#!/usr/bin/env python3
"""Check an optional panel plan. Use --strict for the full version 1 record."""
import argparse
import json
import math
from pathlib import Path
import re

if __package__:
    from .evidence_policy import SUPPORT, check_use, check_study
    from .mechanism_review import COMPARISONS, review_links, review_views
else:
    import sys
    if str(Path(__file__).resolve().parent) not in sys.path:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
    from evidence_policy import SUPPORT, check_use, check_study
    from mechanism_review import COMPARISONS, review_links, review_views

ROLES = COMPARISONS | {'orientation', 'validation', 'finding', 'explanation', 'limits'}
KINDS = {'measurement', 'simulation', 'theory', 'schematic', 'layout_mock'}
CHECKS = {'not_checked', 'passes', 'fails_readability', 'fails_mechanism',
          'fails_geometry', 'comparison_prefers_double', 'user_specified_double'}


def validate(plan, *, strict=False, notes=None):
    """Return errors. An optional list receives nonblocking editorial suggestions.

    A panels list is enough for a draft. Marking a plan ready commits to
    identifying each source and its availability, independent of layout.
    """
    errors = []
    suggestions = [] if notes is None else notes
    policy_notes = None if strict else suggestions

    def text_fields(obj, names, prefix, required=False):
        for name in names:
            if not (strict or required or name in obj):
                continue
            if not isinstance(obj.get(name), str) or not obj[name].strip():
                errors.append(f'{prefix}.{name}: nonempty text required')

    def text_list(obj, key, prefix, nonempty=False):
        if not strict and key not in obj:
            return
        value = obj.get(key)
        if not isinstance(value, list) or (nonempty and not value):
            errors.append(f'{prefix}: text list required')
            return
        if any(not isinstance(x, str) or not x.strip() for x in value):
            errors.append(f'{prefix}: every entry must be nonempty text')

    if not isinstance(plan, dict):
        return ['plan: object required']
    version = plan.get('schema_version', None if strict else 1)
    if type(version) is not int or version != 1:
        errors.append('schema_version: integer 1 required')
    if plan.get('status', None if strict else 'draft') not in ('draft', 'ready'):
        errors.append('status: draft or ready required')
    ready = plan.get('status') == 'ready'
    errors.extend(review_links(plan, ready=ready))
    if ready:
        def check_sentinels(value, path):
            if isinstance(value, str) and value.strip().casefold().startswith(('missing:', 'replace with')):
                errors.append(f'{path}: unresolved explicit placeholder in ready record')
            elif isinstance(value, dict):
                for key, child in value.items(): check_sentinels(child, f'{path}.{key}')
            elif isinstance(value, list):
                for i, child in enumerate(value): check_sentinels(child, f'{path}[{i}]')
        check_sentinels(plan, 'plan')
    text_fields(plan, ('figure_id','claim','discrimination','main_text_location','journal_article_type','style_semantics'), 'plan')
    for key in ('evidence_sequence', 'deliverables', 'open_checks'):
        text_list(plan, key, key, nonempty=strict and key != 'open_checks')
    if ready and plan.get('open_checks'):
        errors.append('ready: resolve open checks or keep status draft')
    layout = plan.get('layout', None if strict else {})
    if not isinstance(layout, dict):
        errors.append('layout: object required')
    else:
        text_fields(layout, ('reason', 'column', 'single_column_check'), 'layout')
        column = layout.get('column')
        check = layout.get('single_column_check')
        if strict:
            if column not in ('single', 'double') and not (not ready and column == 'pending' and check == 'not_checked'):
                errors.append('layout.column: single or double required')
            if not isinstance(check, str) or check not in CHECKS:
                errors.append('layout.single_column_check: invalid assessment')
        elif ready and (check == 'not_checked' or column == 'pending' or
                        (column == 'single' and check in ('fails_readability', 'fails_mechanism', 'fails_geometry'))):
            suggestions.append('Inspect the chosen layout at final size for readability and scientific meaning.')
        elif ready and column == 'double' and check != 'user_specified_double':
            if check in (None, 'passes') or not layout.get('reason'):
                suggestions.append('Compare a column-width redraw at identical type size. '
                                   'Identify the relationship or feature gained by spanning both columns.')
        for dim in ('width_mm','height_mm'):
            if not strict and dim not in layout:
                continue
            v = layout.get(dim)
            if not ready and v is None and (not strict or column == 'pending'):
                continue
            try:
                valid_size = type(v) in (int, float) and math.isfinite(v) and v > 0
            except (OverflowError, TypeError, ValueError):
                valid_size = False
            if not valid_size:
                errors.append(f'layout.{dim}: positive finite representable number required')
        if strict and ready:
            if column == 'single' and check != 'passes':
                errors.append('ready single column: assessment must pass')
            if column == 'double' and (not isinstance(check, str) or check not in {'fails_readability','fails_mechanism','fails_geometry','comparison_prefers_double','user_specified_double'}):
                errors.append('ready double column: record comparison benefit, narrow failure or user choice')
    place = plan.get("place", "main_figure")
    if not isinstance(place, str) or not place.strip():
        errors.append("place: nonempty text required")
    elif strict and place not in ("main_figure",) + SUPPORT:
        errors.append("place: choose a main or supporting figure destination")
    if "study" in plan:
        errors.extend(check_study(plan["study"], notes=policy_notes))
    panels = plan.get('panels')
    if not isinstance(panels, list) or not panels:
        errors.append('panels: nonempty list required'); return errors
    if place == 'main_figure':
        issues, advice = review_views(panels, strict=strict, label='Main panel')
        errors.extend(issues)
        suggestions.extend(advice)
    ids = set()
    for i, p in enumerate(panels):
        pre = f'panels[{i}]'
        if not isinstance(p, dict) or not p:
            errors.append(f'{pre}: nonempty object required')
            continue
        text_fields(p, ('id','claim','observable_units','conditions','role','processed_source',
                        'transforms','script_parameters','comparison','uncertainty','challenge','visual_encoding'), pre)
        text_fields(p, ('raw_source', 'data_kind', 'data_status'), pre, required=ready)
        if ready and isinstance(p.get('raw_source'), str) and re.match(r'^\s*(?:todo|tbd)\b', p['raw_source'], re.I):
            errors.append(f'{pre}.raw_source: identify the data, derivation or schematic basis.')
        pid = p.get('id')
        if isinstance(pid, str):
            if pid in ids: errors.append(f'{pre}.id: duplicate')
            ids.add(pid)
        if strict and isinstance(p.get('role'), str) and p['role'] not in ROLES:
            errors.append(f'{pre}.role: invalid role')
        if ready or "evidence_use" in p or "interval_kind" in p:
            evidence = dict(p)
            if place in SUPPORT:
                evidence["support_display"] = "plot"
            errors.extend(check_use(evidence, place, pre, diagnostic=p.get("role") == "validation",
                                    notes=policy_notes))
        text_list(p, 'secondary_roles', f'{pre}.secondary_roles')
        secondary = p.get('secondary_roles')
        if strict and isinstance(secondary, list) and any(isinstance(x, str) and x not in ROLES for x in secondary):
            errors.append(f'{pre}.secondary_roles: invalid role')
        if isinstance(p.get('data_kind'), str) and p['data_kind'] not in KINDS:
            errors.append(f'{pre}.data_kind: invalid source kind')
        if 'data_status' in p and p['data_status'] not in ('available','missing','planned','not_applicable'):
            errors.append(f'{pre}.data_status: invalid status')
        if p.get('data_status') == 'planned':
            text_fields(p, ('action','expected_information'), pre)
            if not strict and ('action' not in p or 'expected_information' not in p):
                suggestions.append(f'{pre}: consider what the proposed analysis would resolve.')
        if ready and (p.get('data_status') in ('missing','planned') or p.get('data_kind') == 'layout_mock'):
            errors.append(f'{pre}: missing data or layout-only mock cannot support ready research figure')
        if ready and p.get('data_status') == 'not_applicable' and p.get('data_kind') != 'schematic':
            errors.append(f'{pre}: quantitative panel needs available data or a defining calculation')
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('record', type=Path)
    parser.add_argument('--strict', action='store_true', help='require the complete version 1 planning record')
    args = parser.parse_args()
    try:
        plan = json.loads(args.record.read_text(encoding='utf-8-sig'))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(f'Cannot read record: {exc}'); return 2
    notes = []
    errors = validate(plan, strict=args.strict, notes=notes)
    for note in notes:
        print('Review:', note)
    for error in errors:
        print('Fix:', error)
    if not errors:
        print('Plan checked. Verify the science, files and rendered figure separately.')
    return int(bool(errors))

if __name__ == '__main__':
    raise SystemExit(main())
