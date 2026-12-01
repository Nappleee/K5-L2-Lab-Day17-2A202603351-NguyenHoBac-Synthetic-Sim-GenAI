"""Validate Day 17 deliverables; optionally render AI label overlays for review."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from simkit.cvat import parse_xml
from simkit.labels import ROAD


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--overlays', action='store_true')
    args = parser.parse_args()
    images = {}
    hashes = set()
    groups = Counter()
    for path in sorted((ROOT / 'ai_images').iterdir()):
        if path.suffix.lower() not in {'.png', '.jpg', '.jpeg', '.webp'}:
            continue
        match = re.fullmatch(r'g([1-5])_\d{2}\.(png|jpg|jpeg|webp)', path.name)
        if not match:
            raise ValueError(f'Unexpected image filename: {path.name}')
        groups[match[1]] += 1
        with Image.open(path) as im:
            im.load()
            images[path.name] = im.size
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest in hashes:
            raise ValueError(f'Duplicate image: {path.name}')
        hashes.add(digest)
    if not 20 <= len(images) <= 30 or any(groups[str(g)] < 4 for g in range(1, 6)):
        raise ValueError(f'Need 20–30 images and >=4 per group: {dict(groups)}')
    found = parse_xml(ROOT / 'ai_images/boxes.xml', 'Day17-ai-images', images, ROAD)
    classes = Counter()
    occluded = 0
    for filename, boxes in found.items():
        if not boxes:
            raise ValueError(f'No boxes: {filename}')
        for box in boxes:
            classes[box['label']] += 1
            occluded += int(box['occluded'])
            x1, y1, x2, y2 = box['bounds']
            if min(x2 - x1, y2 - y1) < 20:
                raise ValueError(f'Box smaller than 20 px: {filename}: {box}')
        if args.overlays:
            im = Image.open(ROOT / 'ai_images' / filename).convert('RGB')
            draw = ImageDraw.Draw(im)
            colors = {'person': '#ff4444', 'car': '#00ccff', 'bus': '#ffff00'}
            for box in boxes:
                bounds = box['bounds']
                color = colors[box['label']]
                draw.rectangle(bounds, outline=color, width=3)
                text = box['label'] + (' [occ]' if box['occluded'] == '1' else '')
                draw.text((bounds[0] + 2, max(0, bounds[1] - 13)), text, fill=color, stroke_width=1, stroke_fill='black')
            dest = ROOT / 'out/ai_overlays' / filename
            dest.parent.mkdir(parents=True, exist_ok=True)
            im.resize((960, 540)).save(dest)
    review = (ROOT / 'report/carla_review.md').read_text(encoding='utf-8')
    if len(re.findall(r'^## \d{2}\. ', review, re.M)) != 30:
        raise ValueError('CARLA report must contain 30 image sections')
    for label in ['Hiện trạng', 'Nhận xét nhãn', 'Cần cải thiện kịch bản']:
        if len(re.findall(rf'^- \*\*{label}:\*\*\s+\S', review, re.M)) != 30:
            raise ValueError(f'Missing CARLA review content: {label}')
    if '## Tổng kết cả lô' not in review:
        raise ValueError('Missing batch summary')
    for path in [ROOT / 'report/carla_review.md', ROOT / 'report/ai_images.md']:
        content = path.read_text(encoding='utf-8')
        for ref in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', content):
            if not ref.startswith(('https://', 'http://', '#')) and not (path.parent / ref).exists():
                raise ValueError(f'Broken link in {path.name}: {ref}')
    manifest = json.loads((ROOT / 'report/generation_manifest.json').read_text(encoding='utf-8'))
    if {r['file'] for r in manifest['images']} != set(images):
        raise ValueError('Prompt manifest/image mismatch')
    for row in manifest['images']:
        path = ROOT / 'ai_images' / row['file']
        if hashlib.sha256(path.read_bytes()).hexdigest() != row['sha256']:
            raise ValueError(f'Image hash mismatch: {row["file"]}')
    result = {'images': len(images), 'groups': dict(groups), 'boxes': dict(classes),
              'total_boxes': sum(classes.values()), 'occluded_boxes': occluded,
              'carla_reviews': 30, 'status': 'PASS'}
    out = ROOT / 'out/submission_validation.json'
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
