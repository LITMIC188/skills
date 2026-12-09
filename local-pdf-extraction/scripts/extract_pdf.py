"""Cross-platform local PDF extraction; no package installation or overwrites."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def select_backend(requested, explicit_binary):
    binary = explicit_binary or shutil.which('pdftotext')
    if explicit_binary and not Path(explicit_binary).is_file():
        raise ValueError('The selected pdftotext executable does not exist')
    choices = {'pdftotext': bool(binary), 'pypdf': bool(importlib.util.find_spec('pypdf')),
               'pdfplumber': bool(importlib.util.find_spec('pdfplumber')),
               'pymupdf': bool(importlib.util.find_spec('fitz'))}
    if requested != 'auto':
        if not choices[requested]:
            raise ValueError(f'Backend unavailable: {requested}; use an authorized isolated runtime')
        return requested, binary
    for name, available in choices.items():
        if available:
            return name, binary
    raise ValueError('No PDF text backend available; no packages were installed')


def extract(source, backend, binary):
    if backend == 'pdftotext':
        result = subprocess.run([binary, '-enc', 'UTF-8', str(source), '-'],
                                capture_output=True, timeout=120, check=False)
        if result.returncode:
            raise ValueError(result.stderr.decode('utf-8', errors='replace').strip() or 'pdftotext failed')
        text = result.stdout.decode('utf-8', errors='replace')
        return text, len(text.rstrip('\f\n').split('\f'))
    if backend == 'pypdf':
        from pypdf import PdfReader
        reader = PdfReader(str(source))
        if reader.is_encrypted and not reader.decrypt(''):
            raise ValueError('Encrypted PDF requires a supported password workflow')
        pages = [page.extract_text() or '' for page in reader.pages]
    elif backend == 'pdfplumber':
        import pdfplumber
        with pdfplumber.open(source) as pdf:
            pages = [page.extract_text() or '' for page in pdf.pages]
    else:
        import fitz
        with fitz.open(source) as pdf:
            if pdf.needs_pass:
                raise ValueError('Encrypted PDF requires a supported password workflow')
            pages = [page.get_text() for page in pdf]
    return '\n\f\n'.join(pages), len(pages)


def publish_text(target, text):
    """Publish only a completed file, atomically and without replacement."""
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix='.pdf-text-', suffix='.tmp', dir=target.parent)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8', newline='\n') as stream:
            stream.write(text)
            stream.flush()
            os.fsync(stream.fileno())
        counter = 1
        while True:
            candidate = target if counter == 1 else target.with_name(f'{target.stem}-{counter}{target.suffix}')
            try:
                os.link(temporary, candidate)
                return candidate
            except FileExistsError:
                counter += 1
    finally:
        Path(temporary).unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--output-dir', type=Path)
    parser.add_argument('--recursive', action='store_true')
    parser.add_argument('--backend', choices=['auto', 'pdftotext', 'pypdf', 'pdfplumber', 'pymupdf'], default='auto')
    parser.add_argument('--pdftotext')
    args = parser.parse_args()
    source = args.source.resolve()
    try:
        if not source.exists():
            raise ValueError('Source does not exist')
        if args.output and args.output_dir:
            raise ValueError('Choose --output or --output-dir, not both')
        if source.is_dir() and args.output:
            raise ValueError('Directory input requires --output-dir, not --output')
        if source.is_file() and source.suffix.lower() != '.pdf':
            raise ValueError('Source must be a PDF')
        backend, binary = select_backend(args.backend, args.pdftotext)
        if source.is_dir():
            files = sorted(p.resolve() for p in (source.rglob('*') if args.recursive else source.iterdir())
                           if p.is_file() and p.suffix.lower() == '.pdf')
        else:
            files = [source]
        if not files:
            raise ValueError('No selected PDF files found')
        results = []
        for pdf in files:
            try:
                text, pages = extract(pdf, backend, binary)
                if not text.strip():
                    raise ValueError('No extractable text; OCR needed, no output written')
                target = (args.output.resolve() if args.output else
                          (args.output_dir.resolve() / pdf.with_suffix('.txt').name if args.output_dir else pdf.with_suffix('.txt')))
                if target == pdf:
                    raise ValueError('Output must differ from input')
                if target.suffix.lower() != '.txt':
                    raise ValueError('Output must have a .txt extension')
                output = publish_text(target, text)
                results.append({'source': str(pdf), 'output': str(output), 'backend': backend, 'pages': pages, 'characters': len(text)})
            except Exception as error:
                results.append({'source': str(pdf), 'error': str(error)})
        print(json.dumps({'results': results}, ensure_ascii=False))
        return 1 if any('error' in item for item in results) else 0
    except Exception as error:
        print(json.dumps({'error': str(error)}, ensure_ascii=False))
        return 2


if __name__ == '__main__':
    sys.exit(main())
