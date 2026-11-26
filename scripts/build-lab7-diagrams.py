"""Compile Lab 7 PlantUML sources to SVG in the Lab 4 style.

Connector and message labels get a white paper halo (as in rebuild-diagrams.py
normalize_flow) so lifelines and arrows never run through readable text.
Requires a local `plantuml` (or scripts/plantuml.jar + java).
"""
import shutil
import subprocess
from pathlib import Path
from xml.etree import ElementTree as ET

NS = 'http://www.w3.org/2000/svg'
ROOT = Path(__file__).resolve().parents[1]
LAB7 = ROOT / 'docs/diagrams/lab7'
ET.register_namespace('', NS)
ET.register_namespace('xlink', 'http://www.w3.org/1999/xlink')


def compile_sources():
    sources = sorted(LAB7.glob('*.puml'))
    jar = ROOT / 'scripts/plantuml.jar'
    cmd = ['plantuml'] if shutil.which('plantuml') else ['java', '-jar', str(jar)]
    subprocess.run(cmd + ['-tsvg', *map(str, sources)], check=True)
    return [source.with_suffix('.svg') for source in sources]


def add_halo(path):
    tree = ET.parse(path)
    root = tree.getroot()
    for group in root.iter('{' + NS + '}g'):
        if group.get('class') not in ('link', 'message'):
            continue
        for text in group.iter('{' + NS + '}text'):
            text.set('stroke', '#ffffff')
            text.set('stroke-width', '3')
            text.set('stroke-linejoin', 'round')
            text.set('paint-order', 'stroke')
    tree.write(path, encoding='utf-8', xml_declaration=True)


def main():
    svgs = compile_sources()
    for svg in svgs:
        add_halo(svg)
    print(f'Built {len(svgs)} Lab 7 diagrams')


if __name__ == '__main__':
    main()
