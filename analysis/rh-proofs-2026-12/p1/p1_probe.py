"""P1 probe: constructed-ITF reuse at Lean-code level (math-research ROADMAP P1).

Usage: python3 -I p1_probe.py <lean_root> <families.json> > p1.out.txt

<lean_root> contains OAI/ and ComparatorChallenges/ of openai/math (treated as untrusted data:
only read as text; nothing is executed or built).

Interpretation fixed BEFORE looking at results (2026-12-14):
* "library" = OAI.<Area>.<Topic> (second-level directory), same unit as analysis/openai-math/cross.py;
  areas without sub-directories (e.g. OAI.Hierarchy) count as one library OAI.<Area>.
* "utility" libraries = OAI.Tactic.*, OAI.Internal.* (and modules directly under OAI.Tactic / OAI.Internal).
  They are reported but do NOT count as a shared core for the P1 verdict.
* A family's closure = union of transitive OAI-module import closures of the solution modules of its
  Comparator challenges (as linked from lean/docs/<family>.md).
* Imports: every token after `import` on lines of the form `[public] [meta] import A B ...`
  (same line-start convention as census.py). Mathlib/Batteries/Lean/Std/Init are external and ignored.
* Declaration counts are a text-level count of lines starting with theorem/lemma/def/abbrev/structure/
  class/instance/inductive (after attributes/modifiers). They measure what is DEFINED in shared modules,
  not what is USED; usage needs a compiled environment and is out of P1 scope.
"""
import json, os, re, sys, collections

root = sys.argv[1]
fams = json.load(open(sys.argv[2]))
oai = os.path.join(root, "OAI")
cc = os.path.join(root, "ComparatorChallenges")

IMP = re.compile(r"^\s*(?:public\s+)?(?:meta\s+)?import\s+(.+?)\s*$")
DECL = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|nonrec|partial|unsafe|public)\s+)*"
                  r"(theorem|lemma|def|abbrev|structure|class|instance|inductive)\b")
UTIL = ("OAI.Tactic", "OAI.Internal")

mod2file = {}
for dp, dn, fn in os.walk(oai):
    for f in fn:
        if f.endswith(".lean"):
            p = os.path.join(dp, f)
            rel = os.path.relpath(p, root)[:-5]
            mod2file[rel.replace(os.sep, ".")] = p
print(f"OAI modules on disk: {len(mod2file)}")

_imports, _lines, _decls = {}, {}, {}
def scan(m):
    if m in _imports:
        return
    p = mod2file.get(m)
    out = []
    lines = decls = 0
    if p:
        with open(p, encoding="utf-8", errors="replace") as fh:
            # Same convention as analysis/openai-math/census.py: any line starting with `import`
            # is treated as an import (Lean only allows imports in the header).
            for ln in fh:
                lines += 1
                mm = IMP.match(ln)
                if mm:
                    for tok in mm.group(1).split():
                        if tok.startswith("OAI."):
                            out.append(tok)
                    continue
                if DECL.match(ln):
                    decls += 1
    _imports[m], _lines[m], _decls[m] = out, lines, decls

missing = set()
def closure(start):
    seen, stack = set(), [start]
    while stack:
        m = stack.pop()
        if m in seen:
            continue
        seen.add(m)
        if m not in mod2file:
            missing.add(m)
            continue
        scan(m)
        stack.extend(_imports[m])
    return seen

def lib(m):
    # OAI.<Area>.<Topic>.<...> -> OAI.<Area>.<Topic>; flat areas (OAI.<Area>.<File>) -> OAI.<Area>
    p = m.split(".")
    return ".".join(p[:3]) if len(p) >= 4 else ".".join(p[:2])

def is_util(m):
    return m.startswith(UTIL)

sol = {}
for fam, chs in fams.items():
    for c in chs:
        j = os.path.join(cc, c + ".json")
        if os.path.exists(j):
            sol.setdefault(fam, []).append((c, json.load(open(j))["solution_module"]))

fam_clos = {}
ch_clos = {}
print("\n== per-challenge closures (OAI modules, lines) ==")
for fam in sorted(sol):
    u = set()
    for c, s in sol[fam]:
        cl = closure(s)
        ch_clos[c] = cl
        u |= cl
        print(f"{fam} {c:28s} modules={len(cl):6d} lines={sum(_lines.get(x,0) for x in cl):9d}")
    fam_clos[fam] = u
    print(f"{fam} {'(family union)':28s} modules={len(u):6d} lines={sum(_lines.get(x,0) for x in u):9d}")
if missing:
    print(f"\nWARNING: {len(missing)} imported OAI modules not found on disk, e.g. {sorted(missing)[:5]}")

def libs_of(ms):
    c = collections.Counter(lib(m) for m in ms)
    return c

def top(counter, n=None):
    # deterministic: by count desc, then name (str hashing is randomized under -I)
    items = sorted(counter.items(), key=lambda kv: (-kv[1], kv[0]))
    return items if n is None else items[:n]

print("\n== libraries in each family closure (modules per library) ==")
for fam in sorted(fam_clos):
    print(f"-- {fam}")
    for l, n in top(libs_of(fam_clos[fam]), 25):
        print(f"   {n:6d} {l}")

print("\n== pairwise shared modules between family closures ==")
fl = sorted(fam_clos)
for i in range(len(fl)):
    for j in range(i + 1, len(fl)):
        a, b = fl[i], fl[j]
        sh = fam_clos[a] & fam_clos[b]
        core = {m for m in sh if not is_util(m)}
        print(f"{a} & {b}: shared={len(sh)} non-utility={len(core)} decls(non-utility)={sum(_decls.get(m,0) for m in core)}")
        for l, n in top(libs_of(core), 12):
            print(f"      {n:6d} {l}")

print("\n== challenge-level: ERH/HeckeArtin vs abc-type challenges (non-utility shared modules) ==")
erh = ch_clos.get("ExtendedRiemannHypothesis", set()) | ch_clos.get("HeckeArtin", set())
for c in ["ClassicalABC", "EffectiveABC", "SharpHigherABC", "MinimalFourTermException", "Schanuel"]:
    if c in ch_clos:
        sh = {m for m in (erh & ch_clos[c]) if not is_util(m)}
        print(f"ERH-family & {c:26s} shared non-utility modules={len(sh):5d} decls={sum(_decls.get(m,0) for m in sh):6d} libs={dict(top(libs_of(sh), 6))}")

abc4 = set()
for c in ["ClassicalABC", "EffectiveABC", "SharpHigherABC", "MinimalFourTermException"]:
    abc4 |= ch_clos.get(c, set())
print(f"\nabc 4-challenge union: modules={len(abc4)} lines={sum(_lines.get(m,0) for m in abc4)}")
print(f"ERH-family & abc-4 union: shared modules={len(erh & abc4)} (non-utility {len({m for m in erh & abc4 if not is_util(m)})}); ERH+abc4 union={len(erh | abc4)}")

print("\n== P1-c: ERH-family closure, inside vs outside its own directory ==")
own = "OAI.NumberTheory.ExtendedRiemannHypothesis"
inside = {m for m in erh if m.startswith(own + ".") or m == own}
outside = erh - inside
print(f"ERH-family closure modules={len(erh)} lines={sum(_lines.get(m,0) for m in erh)}")
print(f"  inside {own}: {len(inside)} modules")
print(f"  outside: {len(outside)} modules; by library:")
for l, n in top(libs_of(outside), 20):
    print(f"      {n:6d} {l}")
print(f"  files on disk under {own}: {sum(1 for m in mod2file if m.startswith(own + '.'))}")

print("\n== hub candidates: non-utility libraries reached by >=2 of the families 382/383/384 ==")
reach = collections.defaultdict(set)
for fam in ("382", "383", "384"):
    for m in fam_clos.get(fam, ()):
        if not is_util(m):
            reach[lib(m)].add(fam)
for l, fs in sorted(reach.items(), key=lambda kv: (-len(kv[1]), kv[0])):
    if len(fs) >= 2:
        in379 = any(lib(m) == l for m in fam_clos.get("379", ()))
        print(f"   {l:60s} families={sorted(fs)} also_in_379_closure={in379}")

print("\n== family 379 libraries reached from 382/383/384 closures (entry from the complexity lineage) ==")
l379 = {lib(m) for m in fam_clos.get("379", ()) if not is_util(m)}
for fam in ("382", "383", "384"):
    hit = sorted({lib(m) for m in fam_clos.get(fam, ()) if not is_util(m)} & l379)
    print(f"   {fam}: {hit}")

print("\n== P1-d: declarations DEFINED in ERH-library modules that the abc closures import ==")
erh_lib_in_abc = {m for m in abc4 if m.startswith(own + ".")}
print(f"ERH-library modules in abc-4 union: {len(erh_lib_in_abc)}; text-level declarations defined there: "
      f"{sum(_decls.get(m,0) for m in erh_lib_in_abc)}")
for c in ["ClassicalABC", "EffectiveABC", "SharpHigherABC", "MinimalFourTermException"]:
    s = {m for m in ch_clos.get(c, ()) if m.startswith(own + ".")}
    print(f"   {c:26s} ERH-library modules={len(s):3d} decls={sum(_decls.get(m,0) for m in s)}")

def sub(m, k=4):
    return ".".join(m.split(".")[:k])

print("\n== shared core ERH & abc-4, by sub-library (4th level) ==")
core = {m for m in (erh & abc4) if not is_util(m)}
for l, n in top(collections.Counter(sub(m) for m in core), 30):
    print(f"   {n:5d} {l}")
kw = re.compile(r"Tensor|Adelic|Hodge|Height|Comparison|Spectrum|Strassen|Placement|Product", re.I)
print("\n== keyword-matching module paths in the ERH & abc-4 shared core (first 40) ==")
for m in sorted(m for m in core if kw.search(m))[:40]:
    print("   ", m)
print(f"   ... total keyword matches: {sum(1 for m in core if kw.search(m))} of {len(core)}")

print("\n== fan-in to OAI.NumberTheory.Transcendence across the whole library ==")
tgt = "OAI.NumberTheory.Transcendence"
src_libs = collections.Counter()
for m in mod2file:
    if m.startswith(tgt + "."):
        continue
    scan(m)
    if any(t.startswith(tgt + ".") for t in _imports[m]):
        src_libs[lib(m)] += 1
print(f"modules outside {tgt} that import it directly: {sum(src_libs.values())} in {len(src_libs)} libraries")
for l, n in top(src_libs, 25):
    print(f"   {n:5d} {l}")

print("\n== complexity-lineage entry: which ERH modules import family-379 libraries directly ==")
l379_mods = {m for m in fam_clos.get("379", ()) if not is_util(m)}
for m in sorted(erh):
    if m in l379_mods:
        continue
    hits = sorted({lib(t) for t in _imports.get(m, ()) if t in l379_mods})
    if hits:
        print(f"   {m}  ->  {hits}")
print(f"MatrixExponent solution module in ERH closure: {'OAI.LinearAlgebra.SpectralBooks.ExactExponent' in erh}")
tr = {m for m in fam_clos.get('382', ()) if m.startswith('OAI.NumberTheory.Transcendence.')}
print(f"Transcendence modules (382 closure) importing any family-379 module: "
      f"{sum(1 for m in tr if any(t in l379_mods for t in _imports.get(m, ())))}")
