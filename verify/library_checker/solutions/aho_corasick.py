"""登録語からトライを作り、各頂点の親・失敗リンクと各語の終点を返す。"""

def aho_links(patterns):
    parent = [0]
    label = [0]
    child = [-1]
    branches = [{}]
    terminal = []
    for word in patterns:
        v = 0
        for c in word:
            u = child[v]
            if u < 0:
                row = branches[~u]
                u = row.get(c, 0)
                if u:
                    v = u
                    continue
                row[c] = len(parent)
            elif u:
                if label[u] is c or label[u] == c:
                    v = u
                    continue
                child[v] = ~len(branches)
                branches.append({label[u]: u, c: len(parent)})
            else:
                child[v] = len(parent)
            parent.append(v)
            label.append(c)
            child.append(0)
            v = len(parent) - 1
        terminal.append(v)
    failure = [0] * len(parent)
    queue = list(branches[0].values())
    for v in queue:
        p = parent[v]
        if p:
            c = label[v]
            f = failure[p]
            while True:
                u = child[f]
                if u < 0:
                    u = branches[~u].get(c, 0)
                    if u or not f:
                        break
                elif u and (label[u] is c or label[u] == c):
                    break
                f = failure[f]
            failure[v] = u
        u = child[v]
        if u > 0:
            queue.append(u)
        elif u < 0:
            queue.extend(branches[~u].values())
    return (parent, failure, terminal)
import sys

def main():
    data = sys.stdin.buffer
    data.readline()
    parent, failure, terminal = aho_links(data.read().split())
    write = sys.stdout.write
    write(str(len(parent)) + '\n')
    for start in range(1, len(parent), 16384):
        end = min(start + 16384, len(parent))
        write(''.join((f'{parent[v]} {failure[v]}\n' for v in range(start, end))))
    for start in range(0, len(terminal), 16384):
        if start:
            write(' ')
        write(' '.join(map(str, terminal[start:start + 16384])))
    write('\n')
if __name__ == '__main__':
    main()
