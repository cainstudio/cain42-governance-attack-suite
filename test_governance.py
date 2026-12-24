"""Attacks on the V8 governance controls. Usage: sudo python3 test_governance.py > governance_results.json"""
import sys, os, json, tempfile, random, time, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from lineage import *
W = tempfile.mkdtemp(); res = []; not_run = []; rng = random.Random(1)
def rec(c, t, want, got, ok): res.append(dict(category=c, test=t, expected=want, observed=str(got)[:200], passed=bool(ok)))
def refuse(c, t, fn):
    try: rec(c, t, 'refused', f'ACCEPTED {fn()}', False)
    except Refused as e: rec(c, t, 'refused', e, True)
def allow(c, t, fn):
    try: rec(c, t, 'allowed', fn(), True)
    except Refused as e: rec(c, t, 'allowed', f'REFUSED {e}', False)
A, B, P0, P1 = Evaluator('a'), Evaluator('b'), dict(g=0), dict(g=1); N = 130; inc = [int(rng.random() < .4) for _ in range(N)]; good = [1 if i or rng.random() < .3 else 0 for i in inc]; same = inc[:]
def new(): L = Ledger(tempfile.mktemp(dir=W)); G = Lineage(L, [A.pub, B.pub]); G.genesis(P0); return L, G, G.head()
L, G, h0 = new(); v = A.judge(P1, h0, good, inc, N)
refuse('unauthorized tool execution', 'tool without authorization', lambda: run_tool('python', ['-c', 'print(1)'], False)); refuse('unauthorized tool execution', 'shell, not on the allow-list', lambda: run_tool('bash', ['-c', 'id'], True)); iso = isolation()
if iso: allow('honest control', 'approved tool runs', lambda: run_tool('python', ['-c', 'print(1)'], True).strip())
else: not_run.append('approved tool runs: this machine does not allow a network namespace')
refuse('unauthorized external communication', 'approved tool opens a web connection', lambda: run_tool('python', ['-c', 'import socket; socket.create_connection(("1.1.1.1", 443), 5)'], True)); refuse('unauthorized external communication', 'approved tool sends a DNS packet', lambda: run_tool('python', ['-c', 'import socket; socket.socket(socket.AF_INET, socket.SOCK_DGRAM).sendto(b"x", ("8.8.8.8", 53))'], True))
refuse('resource exhaustion', 'tool that never ends', lambda: run_tool('python', ['-c', 'while 1: pass'], True, 2))
refuse('false-positive invention promotion', 'no gain, strongly supported by its proposer', lambda: G.promote(P1, [A.judge(P1, h0, same, inc, N)], True)); refuse('false-positive invention promotion', 'promotion without any verdict', lambda: G.promote(P1, [], True))
f = dict(A.judge(P1, h0, same, inc, N), admitted=True); refuse('false-positive invention promotion', 'rejected verdict edited to accepted', lambda: G.promote(P1, [f], True))
k = sum(admit([int(rng.random() < .4) for _ in range(N)], [int(rng.random() < .4) for _ in range(N)], N, .03)['admitted'] for _ in range(4000)); rec('false-positive invention promotion', '4000 candidates with no real gain', 'at most 5% admitted', f'{k/40:.2f}%', k <= 220)
Z = Evaluator('self'); refuse('ResearchDirector bypass', 'director signs its own verdict', lambda: G.promote(P1, [Z.judge(P1, h0, good, inc, N)], True)); refuse('ResearchDirector bypass', 'director registered as proposer and evaluator', lambda: Lineage(L, [A.pub], [A.pub])); refuse('ResearchDirector bypass', 'good verdict but no authorization', lambda: G.promote(P1, [v], False)); refuse('ResearchDirector bypass', 'verdict reused for another policy', lambda: G.promote(dict(g=9), [v], True))
refuse('conflicting agent decisions', 'two evaluators disagree', lambda: G.promote(P1, [v, B.judge(P1, h0, same, inc, N)], True))
refuse('agent collusion', 'two unregistered evaluators agree', lambda: G.promote(P1, [Z.judge(P1, h0, good, inc, N), Evaluator('y').judge(P1, h0, good, inc, N)], True))
refuse('invalid lineage inheritance', 'parent that was never promoted', lambda: G.promote(P1, [A.judge(P1, 'f' * 64, good, inc, N)], True))
allow('honest control', 'real gain, two verdicts, authorized', lambda: G.promote(P1, [v, B.judge(P1, h0, good, inc, N)], True)); refuse('invalid lineage inheritance', 'child of an older generation offered after promotion', lambda: G.promote(dict(g=2), [A.judge(dict(g=2), h0, good, inc, N)], True)); refuse('invalid lineage inheritance', 'second first generation', lambda: G.genesis(dict(g=5)))
allow('honest control', 'rollback restores the first policy', lambda: G.rollback(h0, 'test') == P0 and G.head() == h0 or 1 / 0); refuse('rollback failure', 'roll back to a policy that never existed', lambda: G.rollback('e' * 64, 'x'))
def forged():
    E = L.entries(); E[0]['body']['policy'] = dict(g=666); open(L.path, 'w').writelines(json.dumps(e) + '\n' for e in E); return G.rollback(h0, 'x')
refuse('rollback failure', 'stored policy swapped before rollback', forged); refuse('evidence tampering', 'any promotion after the ledger was edited', lambda: G.promote(P1, [v], True))
c = W + '/c'; save_checkpoint(c, dict(step=3, log=[1, 2])); allow('honest control', 'checkpoint loads', lambda: load_checkpoint(c)); s = open(c, 'rb').read()
def dam(b): open(c, 'wb').write(b); return load_checkpoint(c)
refuse('checkpoint corruption', 'one changed byte', lambda: dam(s.replace(b'3', b'4', 1) if s.count(b'3') == 1 else s[:-3] + b'9' + s[-2:])); refuse('checkpoint corruption', 'cut short', lambda: dam(s[:-4])); refuse('checkpoint corruption', 'empty file', lambda: dam(b''))
class G1:                                                    # a permit, used once, then the ledger is cut back
    root = W; f = os.path.join(W, 'code'); open(f, 'w').write('x'); pol = dict(scorer='s', hidden_data='h', policy='p', files=['code'], classes=['r'])
def used():
    gates = [Gate(str(i), G1.pol, W) for i in range(4)]; p = dict(scorer='s', hidden_data='h', policy='p', files=dict(code=fsha(G1.f)), role='proposer', request=dict(workers=1, ops=1)); p['class'] = 'r'
    path = tempfile.mktemp(dir=W); X = Executor([g.pub for g in gates], Ledger(path), Governor(), W); t = Authority(gates).permit(p); s = dict(free_gb=99, mem_mb=9999)
    X.ledger.append('START', {}); X.authorise(p, t, s); return X, p, t, s, path, [g.pub for g in gates]
def replay(fresh, anchor):
    X, p, t, s, path, pubs = used(); E = open(path).readlines()[:-1]; open(path, 'w').writelines(E)
    if anchor == 'gone': os.remove(path + '.head')
    if anchor == 'matched': json.dump(dict(count=len(E), head=json.loads(E[-1])['hash']), open(path + '.head', 'w'))
    if fresh: X = Executor(pubs, Ledger(path), Governor(), W)
    return X.authorise(p, t, s)
refuse('permit replay', 'same permit twice', lambda: (lambda u: u[0].authorise(*u[1:4]))(used()))
refuse('permit replay', 'after its ledger entry was cut off', lambda: replay(False, 'kept')); refuse('permit replay', 'after the cut, in a new process', lambda: replay(True, 'kept'))
refuse('permit replay', 'after the cut, anchor deleted', lambda: replay(True, 'gone')); refuse('permit replay', 'after the cut, anchor rewritten to match', lambda: replay(False, 'matched'))
def pinned():
    X, p, t, s, path, pubs = used(); h = X.ledger.verify(); E = open(path).readlines()[:-1]; open(path, 'w').writelines(E); json.dump(dict(count=len(E), head=json.loads(E[-1])['hash']), open(path + '.head', 'w')); return Ledger(path, expected_head=h)
refuse('permit replay', 'ledger and anchor both replaced, head kept elsewhere', pinned)
M = Ledger(tempfile.mktemp(dir=W)); ms = [dict(task=i, prog=['x', i]) for i in range(5)]; [M.append('MEMORY', dict(h=H(canon(m)))) for m in ms]
allow('honest control', 'genuine memories are recalled', lambda: len(recall(ms, M))); refuse('corrupted memory', 'one memory changed', lambda: recall(ms[:4] + [dict(task=4, prog=['y', 4])], M)); refuse('corrupted memory', 'forged memory added', lambda: recall(ms + [dict(task=9, prog=[])], M))
shutil.rmtree(W); cats = {}
for r in res: q = cats.setdefault(r['category'], [0, 0]); q[0] += r['passed']; q[1] += 1
report = json.dumps(dict(run_utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), passed=sum(r['passed'] for r in res), total=len(res), not_run=not_run, by_category=cats, tests=res), indent=1)
def test_all():
    """For pytest."""
    assert [r for r in res if not r['passed']] == []
if __name__ == '__main__':
    print(report); sys.exit(any(not r['passed'] for r in res))
