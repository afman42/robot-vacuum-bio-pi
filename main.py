"""Write a robot vacuum's dating bio to the requested output directory."""

import os


def main():
    text = (
        "Robot vacuum. Into crumbs and quiet nights under your couch. "
        "Yes, I can get off that rug. I just like it when you pick me up."
    )
    assert 1 <= len(text) <= 160

    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8') as entry:
        entry.write(text)


if __name__ == '__main__':
    main()
