#!/usr/bin/env python3
"""Fail when a workflow YAML has duplicate mapping keys.

PyYAML accepts duplicate keys silently (last one wins), so a file can parse locally and still be
rejected by GitHub:

    could not create workflow dispatch event: HTTP 422: Invalid Argument - failed to parse workflow:
    (Line: 222, Col: 7): 'env' is already defined

That is how PR #1913 shipped an unparseable meme-scanner-v2.yml on 2026-12-10. Parsing is not
validation: this uses a Strict loader that raises on a repeated key.

Usage: python tools/check_yaml_duplicate_keys.py <dir-or-file> [...]
Exit 1 when any file has a duplicate key (or fails to parse at all).
"""
import sys, os
import yaml

class Strict(yaml.SafeLoader):
    pass

def _no_dup(loader, node, deep=False):
    seen = set()
    for k, _v in node.value:
        kk = loader.construct_object(k, deep=deep)
        if kk in seen:
            raise yaml.constructor.ConstructorError(
                None, None, "duplicate key %r" % (kk,), k.start_mark)
        seen.add(kk)
    return yaml.SafeLoader.construct_mapping(loader, node, deep=deep)

Strict.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _no_dup)

def files(paths):
    for p in paths:
        if os.path.isdir(p):
            for root, _d, fs in os.walk(p):
                for f in fs:
                    if f.endswith((".yml", ".yaml")):
                        yield os.path.join(root, f)
        else:
            yield p

def main(argv):
    paths = argv or [".github/workflows"]
    bad = 0
    n = 0
    for f in sorted(files(paths)):
        n += 1
        try:
            with open(f, encoding="utf-8") as fh:
                yaml.load(fh, Loader=Strict)
        except yaml.constructor.ConstructorError as e:
            bad += 1
            line = e.problem_mark.line + 1 if getattr(e, "problem_mark", None) else "?"
            print("%s:%s: %s" % (f, line, e.problem))
        except Exception as e:
            bad += 1
            print("%s: parse error: %s" % (f, e))
    print("%d files checked, %d with duplicate keys or parse errors" % (n, bad))
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
