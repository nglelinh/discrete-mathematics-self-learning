window.EXPLORE_SCENES = {};
(function () {
  const K = window.ExploreKit;

  window.EXPLORE_SCENES["overview"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Discrete Math \u2014 Language of Computer Science" : "To\u00e1n r\u1eddi r\u1ea1c \u2014 Ng\u00f4n ng\u1eef c\u1ee7a Khoa h\u1ecdc M\u00e1y t\u00ednh", L === "en" ? "Click each pillar (\u2197) to inspect structures and formulas" : "B\u1ea5m v\u00e0o t\u1eebng tr\u1ee5 c\u1ed9t (\u2197) \u0111\u1ec3 kh\u00e1m ph\u00e1 c\u1ea5u tr\u00fac & c\u00f4ng th\u1ee9c");
    const c1 = K.card(svg, 42, 102, 274, 466, {
      accent: "#10b981",
      badge: L === "en" ? "PILLAR 1 \u00b7 LOGIC" : "TR\u1ee4 C\u1ed8T 1 \u00b7 LOGIC",
      title: L === "en" ? "Logic, Sets & Relations" : "Logic, T\u1eadp h\u1ee3p & Quan h\u1ec7",
      sub: "Boolean \u00b7 Venn \u00b7 Induction",
      formula: "\u00ac(P\u2227Q) \u2261 \u00acP\u2228\u00acQ",
      targetId: "logic-sets", go: go
    });
    K.block(svg, "venn-sets", 66, 212, 104, 92, { label: "Sets & Venn", targetId: "logic-sets", go: go });
    K.block(svg, "automata-fsm", 188, 212, 104, 92, { label: "Boolean", targetId: "logic-sets", go: go });
    K.block(svg, "binary-tree", 94, 344, 170, 108, { label: "Proof Tree", targetId: "logic-sets", go: go });
    K.mathPill(svg, 179, 498, 224, "De Morgan & Quantifiers", { accent: "#10b981" });
    const c2 = K.card(svg, 343, 102, 274, 466, {
      accent: "#2563eb",
      badge: L === "en" ? "PILLAR 2 \u00b7 COUNTING" : "TR\u1ee4 C\u1ed8T 2 \u00b7 T\u1ed4 H\u1ee2P",
      title: L === "en" ? "Combinatorics & Modular" : "T\u1ed5 h\u1ee3p & S\u1ed1 h\u1ecdc \u0111\u1ed3ng d\u01b0",
      sub: "C(n,k) \u00b7 Recurrence \u00b7 mod m",
      formula: "C(n,k) = n! / k!(n-k)!",
      targetId: "combinatorics", go: go
    });
    K.block(svg, "hash-table", 367, 212, 104, 92, { label: "Modular", targetId: "combinatorics", go: go });
    K.block(svg, "stack-queue", 489, 212, 104, 92, { label: "Recurrence", targetId: "combinatorics", go: go });
    K.block(svg, "bell-curve", 395, 344, 170, 108, { label: "Counting", targetId: "combinatorics", go: go });
    K.mathPill(svg, 480, 498, 224, "Fermat: a^(p-1) \u2261 1 (mod p)", { accent: "#2563eb" });
    const c3 = K.card(svg, 644, 102, 274, 466, {
      accent: "#7c3aed",
      badge: L === "en" ? "PILLAR 3 \u00b7 GRAPHS" : "TR\u1ee4 C\u1ed8T 3 \u00b7 \u0110\u1ed2 TH\u1eca",
      title: L === "en" ? "Graphs, Trees & Algorithms" : "\u0110\u1ed3 th\u1ecb, C\u00e2y & Thu\u1eadt to\u00e1n",
      sub: "BFS/DFS \u00b7 Dijkstra \u00b7 MST",
      formula: "G = (V, E), \u2211deg = 2|E|",
      targetId: "graph-theory", go: go
    });
    K.block(svg, "graph-network", 668, 212, 104, 92, { label: "Graph G", targetId: "graph-theory", go: go });
    K.block(svg, "binary-tree", 790, 212, 104, 92, { label: "MST / Tree", targetId: "graph-theory", go: go });
    K.block(svg, "stack-queue", 696, 344, 170, 108, { label: "BFS Queue", targetId: "graph-theory", go: go });
    K.mathPill(svg, 781, 498, 224, "Shortest Path & Spanning Tree", { accent: "#7c3aed" });
    K.connector(svg, [[316, 330], [343, 330]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[617, 330], [644, 330]], { arrow: true, flow: true, color: "#2563eb" });
    const steps = [
      {
            "ch": "01",
            "title": {
                  "vi": "Logic & Tập hợp",
                  "en": "Logic & Sets"
            },
            "desc": {
                  "vi": "Xây dựng mệnh đề đúng/sai, bảng chân trị và chứng minh quy nạp.",
                  "en": "Builds truth tables, quantifiers, and mathematical induction proofs."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Tổ hợp & Số học",
                  "en": "Combinatorics"
            },
            "desc": {
                  "vi": "Đếm cấu hình $\\binom{n}{k}$, nguyên lý bù trừ và số học đồng dư.",
                  "en": "Counts $\\binom{n}{k}$, inclusion–exclusion, and modular arithmetic."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "Đồ thị & Thuật toán",
                  "en": "Graphs & Algorithms"
            },
            "desc": {
                  "vi": "Mô hình mạng lưới bằng đỉnh–cạnh và tìm đường đi / cây khung tối ưu.",
                  "en": "Models networks with vertices/edges for shortest paths and MSTs."
            }
      }
];
    const groups = [c1, c2, c3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["logic-sets"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Logic, Sets & Relations" : "Logic, T\u1eadp h\u1ee3p & Quan h\u1ec7", L === "en" ? "From truth tables to sets and induction proofs" : "T\u1eeb b\u1ea3ng ch\u00e2n tr\u1ecb \u0111\u1ebfn t\u1eadp h\u1ee3p v\u00e0 ch\u1ee9ng minh quy n\u1ea1p");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Boolean Logic" : "\u0110\u1ea1i s\u1ed1 Boolean",
      sub: "AND / OR / NOT",
      formula: "P \u21d2 Q \u2261 \u00acP \u2228 Q"
    });
    K.block(svg, "automata-fsm", 102, 256, 140, 118, { label: "Truth Table" });
    K.mathPill(svg, 172, 428, 208, "Propositions", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Sets & Functions" : "T\u1eadp h\u1ee3p & \u00c1nh x\u1ea1",
      sub: "\u0110\u01a1n/To\u00e0n/Song \u00e1nh",
      formula: "|A \u222a B| = |A|+|B|-|A\u2229B|"
    });
    K.block(svg, "venn-sets", 410, 256, 140, 118, { label: "Venn Diagram" });
    K.mathPill(svg, 480, 428, 208, "Bijections", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Induction" : "Quy n\u1ea1p to\u00e1n h\u1ecdc",
      sub: "Base + Step",
      formula: "P(k) \u2192 P(k+1)"
    });
    K.block(svg, "binary-tree", 718, 256, 140, 118, { label: "Recursion" });
    K.mathPill(svg, 788, 428, 208, "Proof structure", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "P(0) \u2227 \u2200k(P(k)\u2192P(k+1)) \u21d2 \u2200n P(n)", { accent: "#10b981" });
    const steps = [
      {
            "ch": "01",
            "title": {
                  "vi": "Logic mệnh đề",
                  "en": "Propositions"
            },
            "desc": {
                  "vi": "Phân tích biểu thức Boolean và rút gọn điều kiện bằng luật De Morgan.",
                  "en": "Simplifies Boolean conditions using De Morgan laws."
            }
      },
      {
            "ch": "01",
            "title": {
                  "vi": "Tập hợp",
                  "en": "Sets"
            },
            "desc": {
                  "vi": "Liên hệ hợp/giao tập hợp với phép toán bit và truy vấn dữ liệu.",
                  "en": "Maps union/intersection to bitwise operations and database queries."
            }
      },
      {
            "ch": "01",
            "title": {
                  "vi": "Quy nạp",
                  "en": "Induction"
            },
            "desc": {
                  "vi": "Kiểm chứng tính đúng đắn cho hàm đệ quy và bất biến thuật toán.",
                  "en": "Verifies correctness of recursion and algorithmic invariants."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["combinatorics"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Combinatorics & Modular" : "T\u1ed5 h\u1ee3p & S\u1ed1 h\u1ecdc \u0111\u1ed3ng d\u01b0", L === "en" ? "Counting principles, recurrences, and modular arithmetic" : "K\u1ef9 thu\u1eadt \u0111\u1ebfm, h\u1ec7 th\u1ee9c truy h\u1ed3i v\u00e0 s\u1ed1 h\u1ecdc modulo");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Counting Rules" : "Quy t\u1eafc \u0111\u1ebfm",
      sub: "Nh\u00e2n/C\u1ed9ng/B\u00f9 tr\u1eeb",
      formula: "P(n,k), C(n,k)"
    });
    K.block(svg, "bell-curve", 102, 256, 140, 118, { label: "Combinatorics" });
    K.mathPill(svg, 172, 428, 208, "Binomial coeff", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Recurrences & DP" : "Truy h\u1ed3i & DP",
      sub: "L\u01b0u b\u1ea3ng con",
      formula: "T(n)=2T(n/2)+n"
    });
    K.block(svg, "stack-queue", 410, 256, 140, 118, { label: "DP Table" });
    K.mathPill(svg, 480, 428, 208, "O(n log n) Master", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Modular Math" : "S\u1ed1 h\u1ecdc modulo",
      sub: "Euclid & Fermat",
      formula: "a\u00b7x \u2261 1 (mod m)"
    });
    K.block(svg, "hash-table", 718, 256, 140, 118, { label: "mod m" });
    K.mathPill(svg, 788, 428, 208, "Inverse & CRT", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "DP = Recurrence + Memoization", { accent: "#2563eb" });
    const steps = [
      {
            "ch": "02",
            "title": {
                  "vi": "Đếm cấu hình",
                  "en": "Counting"
            },
            "desc": {
                  "vi": "Sử dụng hoán vị, tổ hợp và nguyên lý bù trừ để tính chính xác số trường hợp.",
                  "en": "Uses permutations, combinations, and inclusion–exclusion."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Truy hồi",
                  "en": "Recurrences"
            },
            "desc": {
                  "vi": "Đánh giá thời gian chạy chia để trị bằng định lý thợ (Master Theorem).",
                  "en": "Solves divide-and-conquer runtimes via the Master Theorem."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Đồng dư",
                  "en": "Modular"
            },
            "desc": {
                  "vi": "Áp dụng Euclid mở rộng và định lý Fermat nhỏ cho bảng băm & mật mã.",
                  "en": "Applies extended Euclid and Fermat's theorem to hashing and crypto."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["graph-theory"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Graphs, Trees & Algorithms" : "\u0110\u1ed3 th\u1ecb, C\u00e2y & Thu\u1eadt to\u00e1n", L === "en" ? "Graph traversal, shortest paths, and minimum spanning trees" : "Duy\u1ec7t \u0111\u1ed3 th\u1ecb, \u0111\u01b0\u1eddng \u0111i ng\u1eafn nh\u1ea5t v\u00e0 c\u00e2y khung nh\u1ecf nh\u1ea5t");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "BFS / DFS" : "Duy\u1ec7t \u0111\u1ed3 th\u1ecb",
      sub: "H\u00e0ng \u0111\u1ee3i & Ng\u0103n x\u1ebfp",
      formula: "O(V + E)"
    });
    K.block(svg, "stack-queue", 102, 256, 140, 118, { label: "Queue/Stack" });
    K.mathPill(svg, 172, 428, 208, "Level / Depth", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Shortest Path" : "\u0110\u01b0\u1eddng ng\u1eafn nh\u1ea5t",
      sub: "Dijkstra / Bellman",
      formula: "d[v] = min(d[u]+w)"
    });
    K.block(svg, "graph-network", 410, 256, 140, 118, { label: "Dijkstra" });
    K.mathPill(svg, 480, 428, 208, "Min-heap relax", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "MST & Topo" : "C\u00e2y khung & Topo",
      sub: "Kruskal + DSU",
      formula: "|T| = |V| - 1"
    });
    K.block(svg, "binary-tree", 718, 256, 140, 118, { label: "MST / DAG" });
    K.mathPill(svg, 788, 428, 208, "Union-Find", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "Dijkstra: O((V + E) log V) \u00b7 Kruskal: O(E log E)", { accent: "#7c3aed" });
    const steps = [
      {
            "ch": "03",
            "title": {
                  "vi": "BFS / DFS",
                  "en": "Traversal"
            },
            "desc": {
                  "vi": "BFS tìm đường ngắn nhất không trọng số; DFS phát hiện chu trình & thành phần liên thông.",
                  "en": "BFS finds unweighted shortest paths; DFS detects cycles and SCCs."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "Relaxation",
                  "en": "Edge Relaxation"
            },
            "desc": {
                  "vi": "Dijkstra dùng min-heap cập nhật khoảng cách ngắn nhất cho cạnh không âm.",
                  "en": "Dijkstra relaxes edges with a min-heap for nonnegative weights."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "MST & DAG",
                  "en": "MST & DAG"
            },
            "desc": {
                  "vi": "Kruskal kết hợp Union-Find nối toàn bộ đồ thị với tổng trọng số nhỏ nhất.",
                  "en": "Kruskal + Union-Find connects all vertices with minimal total weight."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.CourseExplorer.init({
    storageKey: "dm-explore-lang",
    brand: { vi: "Kh\u00e1m ph\u00e1 To\u00e1n r\u1eddi r\u1ea1c", en: "Discrete Math Explorer" },
    docTitle: { vi: "Kh\u00e1m ph\u00e1 To\u00e1n r\u1eddi r\u1ea1c \u2014 Interactive Explorer", en: "Discrete Math Explorer \u2014 Interactive Concept Map" },
    rootId: "overview"
  });
})();
