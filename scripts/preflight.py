"""Read-only local PDF checks and proofs at an intended width. Requires PyMuPDF."""
import argparse
import json
import math
from pathlib import Path

try:
    import pymupdf as pdf
except ImportError:
    import fitz as pdf


def positive(s):
    v = float(s)
    if not math.isfinite(v) or v <= 0:
        raise argparse.ArgumentTypeError("Expected a positive finite number.")
    return v


def rounded(x):
    return round(x, 2)


def inspect(page, opts, folder):
    rect = page.rect
    source_mm = rect.width * 25.4 / 72
    scale = opts.width_mm / source_mm if opts.width_mm else 1.
    zoom = scale * opts.dpi / 72
    if rect.width * rect.height * zoom**2 > 36000000:
        raise ValueError("Preview too large. Reduce --dpi or check page width.")
    num = page.number + 1
    out = dict(page=num, pdf_width_mm=rounded(source_mm),
               print_width_mm=rounded(source_mm * scale),
               print_height_mm=rounded(rect.height * scale * 25.4 / 72),
               page_scale=round(scale, 5))
    for mode, color in [('color', pdf.csRGB), ('gray', pdf.csGRAY)]:
        pix = page.get_pixmap(matrix=pdf.Matrix(zoom, zoom), colorspace=color, alpha=False)
        pix.set_dpi(opts.dpi, opts.dpi)
        pix.save(str(folder / f'p{num:03d}-{mode}.png'))
    spans = [s for block in page.get_text('dict', flags=pdf.TEXTFLAGS_DICT & ~pdf.TEXT_PRESERVE_IMAGES)['blocks']
             for line in block.get('lines', []) for s in line['spans'] if s['text'].strip()]
    sizes = [s['size'] * scale for s in spans]
    warnings = []
    out['fonts'] = sorted(set(s['font'] for s in spans))
    out['text_spans'] = len(spans)
    out['smallest_effective_pt'] = rounded(min(sizes)) if sizes else None
    out['text_review'] = []
    if not spans:
        warnings.append('No extractable text. Check outlines or raster text manually.')
    for span, size in zip(spans, sizes):
        reasons = []
        area = pdf.Rect(span['bbox']) * page.rotation_matrix
        if opts.min_pt and size < opts.min_pt - .001:
            reasons.append('small_including_possible_scripts')
        if any(c in span['text'] for c in ['\ufffd', '\x00']):
            reasons.append('possible_missing_glyph')
        if min(area.x0 - rect.x0, area.y0 - rect.y0, rect.x1 - area.x1, rect.y1 - area.y1) * scale < .5:
            reasons.append('near_page_edge')
        if reasons:
            out['text_review'].append(dict(effective_pt=rounded(size), font=span['font'],
                bbox_pdf_pt=[rounded(x) for x in area], reasons=reasons))
    out['raster_images'] = []
    for image in page.get_image_info():
        a, b, c, d, _, _ = image['transform']
        w, h = math.hypot(a, b), math.hypot(c, d)
        if min(w, h) <= 0:
            warnings.append('Degenerate image placement. Inspect manually.')
            continue
        dpi = min(72 * image['width']/w, 72 * image['height']/h) / scale
        out['raster_images'].append(dict(pixels=[image['width'], image['height']],
            lower_effective_dpi=rounded(dpi),
            below_requested_minimum=(dpi + .5 < opts.min_dpi) if opts.min_dpi else None))
    out['warnings'] = warnings
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('file', type=Path)
    p.add_argument('--out', type=Path, required=True, help='New directory for local proofs')
    p.add_argument('--width-mm', type=positive, help='Print width of the ENTIRE PDF page')
    p.add_argument('--min-pt', type=positive, help='Review threshold for text, including scripts')
    p.add_argument('--min-dpi', type=positive, help='Review threshold for embedded raster images')
    p.add_argument('--dpi', type=int, default=160, help='Preview only')
    p.add_argument('--pages', type=int, nargs='+', help='One-based page numbers, default all')
    opts = p.parse_args()
    if opts.dpi < 1:
        p.error('Preview DPI must be positive.')
    with pdf.open(str(opts.file)) as doc:
        if not doc.is_pdf or doc.needs_pass:
            p.error('Use an accessible PDF.')
        pages = sorted(set(opts.pages)) if opts.pages else list(range(1, len(doc)+1))
        if not pages or min(pages) < 1 or max(pages) > len(doc):
            p.error('Page selection out of range.')
        if opts.out.exists():
            p.error('Output already exists. Choose a new directory.')
        opts.out.mkdir(parents=True, exist_ok=False)
        report = dict(min_pt=opts.min_pt, min_dpi=opts.min_dpi, preview_dpi=opts.dpi,
                      note='Review flags manually. Visual inspection and numerical checks are still needed.',
                      pages=[inspect(doc[n-1], opts, opts.out) for n in pages])
    (opts.out/'report.json').write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding='utf-8')
    for page in report['pages']:
        print('Page', page['page'], 'width_mm', page['print_width_mm'], 'min_pt',
              page['smallest_effective_pt'], 'text_review', len(page['text_review']),
              'raster_count', len(page['raster_images']), 'warnings', len(page['warnings']))


if __name__ == '__main__':
    main()
