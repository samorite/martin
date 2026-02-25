#!/usr/bin/env python3
"""
martinc - minimal Martin prototype compiler
- Parses a small subset of Martin (project, system, enable, deploy, module, agent, flow, memory)
- Builds a simple AST
- Emits JSON MIR

This prototype intentionally supports brace-style or indentation-lite files for examples.
"""
import json
import re
import sys
from typing import List, Dict, Any, Optional


class ParseError(Exception):
    pass


def tokenize_lines(src: str) -> List[str]:
    # Normalize line endings and strip trailing whitespace
    return [line.rstrip() for line in src.splitlines()]


def strip_quotes(s: str) -> str:
    if s.startswith('"') and s.endswith('"'):
        return s[1:-1]
    return s


class ASTNode:
    def __init__(self, kind: str, name: Optional[str] = None, props: Optional[Dict] = None):
        self.kind = kind
        self.name = name
        self.props = props or {}
        self.children: List[ASTNode] = []

    def to_dict(self):
        return {
            'kind': self.kind,
            'name': self.name,
            'props': self.props,
            'children': [c.to_dict() for c in self.children]
        }


class MiniParser:
    def __init__(self, lines: List[str]):
        self.lines = lines
        self.i = 0
        self.n = len(lines)

    def peek(self) -> Optional[str]:
        if self.i >= self.n:
            return None
        return self.lines[self.i]

    def next(self) -> Optional[str]:
        if self.i >= self.n:
            return None
        line = self.lines[self.i]
        self.i += 1
        return line

    def parse(self) -> ASTNode:
        root = ASTNode('Program')
        while True:
            line = self.peek()
            if line is None:
                break
            line = line.strip()
            if not line or line.startswith('#') or line.startswith('//'):
                self.next()
                continue
            if line.lower().startswith('project '):
                root.children.append(self.parse_project())
                continue
            # allow top-level directives
            if line.lower().startswith('create system') or line.lower().startswith('system '):
                # create an implicit anonymous project container
                if not any(c.kind == 'Project' for c in root.children):
                    default_proj = ASTNode('Project', 'Default')
                    root.children.append(default_proj)
                root.children[-1].children.append(self.parse_system())
                continue
            raise ParseError(f'Unexpected top-level line: "{line}" at {self.i+1}')
        return root

    def parse_project(self) -> ASTNode:
        line = self.next().strip()
        m = re.match(r'project\s+("[^"]+"|\S+)', line, flags=re.I)
        if not m:
            raise ParseError('Invalid project declaration: ' + line)
        name = strip_quotes(m.group(1))
        proj = ASTNode('Project', name)
        # parse following indented block or braced block
        self._collect_block_into(proj)
        return proj

    def parse_system(self) -> ASTNode:
        line = self.next().strip()
        # support: create system NAME ... or system NAME ...
        m = re.match(r'(create\s+system|system)\s+("[^"]+"|\S+)', line, flags=re.I)
        if not m:
            raise ParseError('Invalid system declaration: ' + line)
        name = strip_quotes(m.group(2))
        sys = ASTNode('System', name)
        self._collect_block_into(sys)
        return sys

    def _collect_block_into(self, parent: ASTNode):
        # Two styles: braced block { ... } on same or following lines, or indentation style where lines are indented
        # Simple heuristic: if next non-empty stripped line starts with '{', parse until matching '}'
        # Else, collect following lines that are indented (start with 2+ spaces or tab)
        # But also support single-line declarations like 'enable X' following the header line
        # Peek next line
        if self.i >= self.n:
            return
        # If next line starts with '{'
        nextline = self.peek()
        if nextline is None:
            return
        stripped = nextline.strip()
        if stripped.startswith('{'):
            # consume '{'
            self.next()
            depth = 1
            buffer = []
            while True:
                line = self.next()
                if line is None:
                    raise ParseError('Unterminated block')
                s = line.strip()
                if s.startswith('}'): 
                    depth -= 1
                    if depth == 0:
                        break
                if s.endswith('{'):
                    depth += 1
                buffer.append(line)
            # parse buffer lines as sub-declarations
            subparser = MiniParser(buffer)
            subroot = subparser.parse()
            for c in subroot.children:
                parent.children.extend(c.children if c.kind == 'Project' else [c])
            return
        # indentation style: collect lines that start with at least 2 spaces or a tab
        collected = []
        while True:
            if self.i >= self.n:
                break
            line = self.peek()
            if not line:
                self.next()
                continue
            if re.match(r'^(\s{2,}|\t)+\S', line):
                collected.append(line.lstrip())
                self.next()
            else:
                break
        if not collected:
            # maybe there are inline directives immediately following the header (single-line continues)
            # check the header line we consumed earlier's trailing tokens (not implemented in this prototype)
            return
        subparser = MiniParser(collected)
        subroot = subparser.parse()
        for c in subroot.children:
            parent.children.extend(c.children if c.kind == 'Project' else [c])


# Simple AST -> MIR emitter

def build_mir(ast: ASTNode) -> Dict[str, Any]:
    mir = {
        'ir_version': '1.0.0',
        'project': None,
        'systems': []
    }
    # find first Project
    proj = next((c for c in ast.children if c.kind == 'Project'), None)
    if not proj:
        raise ParseError('No project found')
    mir['project'] = { 'name': proj.name, 'metadata': {}, 'systems': [] }
    for child in proj.children:
        if child.kind == 'System':
            sys = { 'id': f"{proj.name}.system.{child.name}", 'name': child.name, 'modules': [], 'agents': [], 'flows': [], 'memory': [], 'deploy': None }
            # process system children
            for s in child.children:
                if s.kind == 'Module':
                    sys['modules'].append({ 'id': s.name, 'props': s.props })
                elif s.kind == 'Agent':
                    sys['agents'].append({ 'id': s.name, 'props': s.props })
                elif s.kind == 'Flow':
                    sys['flows'].append(s.props)
                elif s.kind == 'Memory':
                    sys['memory'].append(s.props)
                elif s.kind == 'Deploy':
                    sys['deploy'] = s.props
                elif s.kind == 'Directive':
                    # handle enable XXX as directives
                    if s.name and s.name.lower().startswith('enable'):
                        key = s.name.split(None,1)[1] if ' ' in s.name else s.name
                        # e.g., enable adaptive interface -> record in metadata
                        mir['project']['metadata'][key] = True
                else:
                    # unknown child types might be directives lines like 'enable' or 'deploy'
                    pass
            mir['project']['systems'].append(sys)
    return mir


def main(argv):
    if len(argv) < 2:
        print('Usage: martinc.py <input.mart>')
        return
    path = argv[1]
    with open(path, 'r', encoding='utf-8') as f:
        src = f.read()
    lines = tokenize_lines(src)
    parser = MiniParser(lines)
    ast = parser.parse()
    mir = build_mir(ast)
    print(json.dumps(mir, indent=2))


if __name__ == '__main__':
    main(sys.argv)
