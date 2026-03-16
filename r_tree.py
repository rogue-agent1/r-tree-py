"""R-Tree — spatial index for rectangles."""
class RTree:
    def __init__(self, max_entries=4):
        self.max = max_entries
        self.entries = []
        self.children = []
        self.is_leaf = True
        self.bbox = None
    def _expand(self, bbox, rect):
        if bbox is None: return rect
        return (min(bbox[0],rect[0]),min(bbox[1],rect[1]),max(bbox[2],rect[2]),max(bbox[3],rect[3]))
    def insert(self, rect, data=None):
        self.bbox = self._expand(self.bbox, rect)
        if self.is_leaf:
            self.entries.append((rect, data))
        else:
            best = min(self.children, key=lambda c: self._area_increase(c.bbox, rect))
            best.insert(rect, data)
            best.bbox = self._expand(best.bbox, rect)
    def _area(self, b):
        return (b[2]-b[0])*(b[3]-b[1]) if b else 0
    def _area_increase(self, bbox, rect):
        return self._area(self._expand(bbox, rect)) - self._area(bbox)
    def query(self, rect):
        results = []
        if self.bbox and not self._overlaps(self.bbox, rect): return results
        if self.is_leaf:
            for r, d in self.entries:
                if self._overlaps(r, rect): results.append((r, d))
        else:
            for c in self.children: results.extend(c.query(rect))
        return results
    def _overlaps(self, a, b):
        return a[0]<=b[2] and a[2]>=b[0] and a[1]<=b[3] and a[3]>=b[1]

if __name__ == "__main__":
    rt = RTree()
    rects = [(0,0,2,2,"A"),(1,1,3,3,"B"),(5,5,7,7,"C"),(6,6,8,8,"D")]
    for x1,y1,x2,y2,name in rects: rt.insert((x1,y1,x2,y2), name)
    hits = rt.query((1,1,2,2))
    names = [d for _,d in hits]
    assert "A" in names and "B" in names
    assert "C" not in names
    print(f"Query (1,1,2,2): {names}")
    print("All tests passed!")
