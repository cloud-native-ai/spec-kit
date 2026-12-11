#!/usr/bin/env python3
"""auto-route.py — 对 drawio 中的边做 A* 正交布线，避免穿过无关图元。

用法：
  python3 auto-route.py in.drawio out.drawio [--step 8] [--margin 6]

原理：
  1. 解析所有 vertex 的绝对矩形；分区框(part)视为背景，不作为障碍。
  2. 对每条边，障碍 = 所有图元 − 源/靶自身 − 源/靶的祖先链。
  3. 以 exit/entry 锚点为起终点，在栅格上跑带转向惩罚的 Dijkstra。
  4. 把路径简化为转折点，写成 <Array as="points"> 的 waypoint。
"""
import argparse
import heapq
import math
import re
import sys
import xml.etree.ElementTree as ET

from architecture_roles import architecture_role


# ---------- 几何 ----------
def rel_geo(cell):
    g = cell.find('mxGeometry')
    if g is None:
        return None
    return tuple(float(g.get(k, 0)) for k in ('x', 'y', 'width', 'height'))


def stylenum(style, key, default):
    m = re.search(rf'(?:^|;){re.escape(key)}=([^;]*)', style)
    if not m:
        return default
    try:
        return float(m.group(1))
    except ValueError:
        return default


class Model:
    def __init__(self, path):
        self.tree = ET.parse(path)
        self.root = self.tree.getroot()
        self.model = self.root.find('.//mxGraphModel')
        self.root_el = self.model.find('root')
        self.cells = {}
        for c in self.root_el.findall('mxCell'):
            self.cells[c.get('id')] = c

    def abs_rect(self, cid):
        x = y = 0.0
        cur, n = cid, 0
        while cur and cur in self.cells and n < 80:
            g = rel_geo(self.cells[cur])
            if g:
                x += g[0]
                y += g[1]
            cur = self.cells[cur].get('parent')
            n += 1
        g = rel_geo(self.cells[cid])
        return (x, y, g[2], g[3]) if g else None

    def ancestors(self, cid):
        out, cur, n = set(), cid, 0
        while cur and cur in self.cells and n < 80:
            out.add(cur)
            cur = self.cells[cur].get('parent')
            n += 1
        return out

    def is_part(self, cid):
        st = self.cells[cid].get('style') or ''
        role = architecture_role(st)
        if role is not None:
            return role == 'zone'
        return 'swimlane' in st and 'dashed=1' in st and 'strokeWidth=2' in st


# ---------- 布线 ----------
class Router:
    def __init__(self, model, step=8, margin=5):
        self.m = model
        self.step = step
        self.margin = margin

    def build_grid(self, obstacles, bbox):
        x0, y0, x1, y1 = bbox
        self.gx0, self.gy0 = x0, y0
        self.nx = int(math.ceil((x1 - x0) / self.step)) + 1
        self.ny = int(math.ceil((y1 - y0) / self.step)) + 1
        blocked = bytearray(self.nx * self.ny)
        mg = self.margin
        for (ox, oy, ow, oh) in obstacles:
            ax0 = max(x0, ox - mg)
            ay0 = max(y0, oy - mg)
            ax1 = min(x1, ox + ow + mg)
            ay1 = min(y1, oy + oh + mg)
            i0 = max(0, int((ax0 - x0) // self.step))
            i1 = min(self.nx - 1, int((ax1 - x0) // self.step))
            j0 = max(0, int((ay0 - y0) // self.step))
            j1 = min(self.ny - 1, int((ay1 - y0) // self.step))
            for j in range(j0, j1 + 1):
                base = j * self.nx
                for i in range(i0, i1 + 1):
                    blocked[base + i] = 1
        return blocked

    def snap(self, p):
        i = int(round((p[0] - self.gx0) / self.step))
        j = int(round((p[1] - self.gy0) / self.step))
        return (max(0, min(self.nx - 1, i)), max(0, min(self.ny - 1, j)))

    def free_near(self, blocked, ij, radius=3):
        """若锚点落在障碍上，找最近的空格。"""
        i0, j0 = ij
        if blocked[j0 * self.nx + i0] != 1:
            return ij
        best = None
        for r in range(1, radius + 1):
            for dj in range(-r, r + 1):
                for di in range(-r, r + 1):
                    i, j = i0 + di, j0 + dj
                    if 0 <= i < self.nx and 0 <= j < self.ny:
                        if blocked[j * self.nx + i] != 1:
                            d = di * di + dj * dj
                            if best is None or d < best[0]:
                                best = (d, (i, j))
            if best:
                return best[1]
        return None

    def mark_used(self, blocked, used_pts, radius=1):
        """把已布线路径标为"高代价"而非"阻塞"：避免共线，但不至于不可达。

        用 2 表示高代价格（走一次 +PENALTY），与原 blocked=1 区分。
        """
        for (px, py) in used_pts:
            ci = int(round((px - self.gx0) / self.step))
            cj = int(round((py - self.gy0) / self.step))
            for dj in range(-radius, radius + 1):
                for di in range(-radius, radius + 1):
                    i, j = ci + di, cj + dj
                    if 0 <= i < self.nx and 0 <= j < self.ny:
                        k = j * self.nx + i
                        if blocked[k] == 0:
                            blocked[k] = 2

    def route(self, blocked, start, goal, turn_penalty=6.0, used_penalty=120.0):
        s = self.free_near(blocked, self.snap(start))
        g = self.free_near(blocked, self.snap(goal))
        if s is None or g is None:
            return None
        DIRS = ((0, -1), (1, 0), (0, 1), (-1, 0))  # 上右下左
        # state: (i,j,dir) dir=-1 表示起点
        INF = float('inf')
        dist = {}
        prev = {}
        pq = [(0.0, s[0], s[1], -1)]
        dist[(s[0], s[1], -1)] = 0.0
        goal_state = None
        while pq:
            d, i, j, dr = heapq.heappop(pq)
            if d > dist.get((i, j, dr), INF):
                continue
            if (i, j) == g:
                goal_state = (i, j, dr)
                break
            for nd, (di, dj) in enumerate(DIRS):
                ni, nj = i + di, j + dj
                if not (0 <= ni < self.nx and 0 <= nj < self.ny):
                    continue
                if blocked[nj * self.nx + ni] == 1:
                    continue
                step_cost = used_penalty if blocked[nj * self.nx + ni] == 2 else 1.0
                if dr != -1 and nd != dr:
                    if (nd - dr) % 2 == 0:
                        continue  # 禁止 180 度掉头
                    step_cost += turn_penalty
                nd2 = d + step_cost
                key = (ni, nj, nd)
                if nd2 < dist.get(key, INF):
                    dist[key] = nd2
                    prev[key] = (i, j, dr)
                    heapq.heappush(pq, (nd2, ni, nj, nd))
        if goal_state is None:
            return None
        # 回溯
        path = []
        cur = goal_state
        while cur in prev:
            path.append(cur)
            cur = prev[cur]
        path.append(cur)
        path.reverse()
        pts = [(self.gx0 + i * self.step, self.gy0 + j * self.step) for (i, j, _d) in path]
        return self.simplify(pts)

    def simplify(self, pts):
        """只保留转折点。"""
        if len(pts) <= 2:
            return pts
        out = [pts[0]]
        for k in range(1, len(pts) - 1):
            a, b, c = pts[k - 1], pts[k], pts[k + 1]
            v1 = (b[0] - a[0], b[1] - a[1])
            v2 = (c[0] - b[0], c[1] - b[1])
            if abs(v1[0] * v2[1] - v1[1] * v2[0]) > 1e-6:
                out.append(b)
        out.append(pts[-1])
        return out


def anchor(rect, fx, fy):
    return (rect[0] + rect[2] * fx, rect[1] + rect[3] * fy)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src')
    ap.add_argument('dst')
    ap.add_argument('--step', type=int, default=8)
    ap.add_argument('--force', action='store_true', help='忽略已有路点强制重算')
    ap.add_argument('--margin', type=int, default=5)
    args = ap.parse_args()

    m = Model(args.src)
    router = Router(m, args.step, args.margin)

    # 全图 bbox
    rects = {}
    for cid, c in m.cells.items():
        if c.get('vertex') != '1':
            continue
        r = m.abs_rect(cid)
        if r:
            rects[cid] = r
    # 外围留 56px 环状走廊，让被包围的边能从外侧绕
    PAD = 56
    x0 = min(r[0] for r in rects.values()) - PAD
    y0 = min(r[1] for r in rects.values()) - PAD
    x1 = max(r[0] + r[2] for r in rects.values()) + PAD
    y1 = max(r[1] + r[3] for r in rects.values()) + PAD
    bbox = (x0, y0, x1, y1)

    all_obst = [(cid, r) for cid, r in rects.items() if not m.is_part(cid)]

    edge_cells = [c for c in m.cells.values() if c.get('edge') == '1']
    USED_PTS = []
    ok = fail = 0
    for c in edge_cells:
        eid = c.get('id')
        s, t = c.get('source'), c.get('target')
        if s not in rects or t not in rects:
            continue
        st = c.get('style') or ''
        p0 = anchor(rects[s], stylenum(st, 'exitX', 0.5), stylenum(st, 'exitY', 0.5))
        p1 = anchor(rects[t], stylenum(st, 'entryX', 0.5), stylenum(st, 'entryY', 0.5))
        rel_set = m.ancestors(s) | m.ancestors(t)
        obstacles = [r for cid, r in all_obst if cid not in rel_set]
        blocked = router.build_grid(obstacles, bbox)
        # 跨边累积"已布线"位置，抑制新线与旧线共线
        router.mark_used(blocked, USED_PTS, radius=1)
        path = router.route(blocked, p0, p1)
        g = c.find('mxGeometry')
        if g is None:
            g = ET.SubElement(c, 'mxGeometry')
            g.set('relative', '1')
            g.set('as', 'geometry')
        if not path:
            # 布线失败：保留原有 waypoint 不动（短边本就该直连）
            fail += 1
            print(f'  KEEP {eid}（保留原走线）')
            continue
        for old in list(g):
            g.remove(old)
        # 去掉首尾（首尾由 exit/entry 决定）
        wps = path[1:-1]
        # 去掉与端点重合的点
        wps = [w for w in wps
               if abs(w[0] - p0[0]) > 1 and abs(w[1] - p0[1]) > 1
               and abs(w[0] - p1[0]) > 1 and abs(w[1] - p1[1]) > 1]
        if wps:
            arr = ET.SubElement(g, 'Array')
            arr.set('as', 'points')
            for wx, wy in wps:
                mp = ET.SubElement(arr, 'mxPoint')
                mp.set('x', f'{wx:.0f}')
                mp.set('y', f'{wy:.0f}')
                mp.set('as', 'waypoint')
        # 记录本边路径点，供后续边避让
        for (wx, wy) in path:
            USED_PTS.append((wx, wy))
        ok += 1

    m.tree.write(args.dst, encoding='utf-8', xml_declaration=True)
    print(f'routed {ok} edges, {fail} failed')
    return 0 if fail == 0 else 1


if __name__ == '__main__':
    sys.exit(main())