(function () {
  "use strict";
  const STORAGE_KEY = "dm-explore-lang";
  const GROUPS = [
{
  "title": {
    "vi": "Phòng thí nghiệm tích hợp (11)",
    "en": "Built-in Interactive Labs (11)"
  },
  "items": [
    {
      "vi": "Mảng & Mảng động (Amortized O(1))",
      "en": "Arrays & Dynamic Arrays",
      "url": "./labs/arrays-dynamic-arrays.html"
    },
    {
      "vi": "Danh sách liên kết (Linked Lists)",
      "en": "Linked Lists",
      "url": "./labs/linked-lists.html"
    },
    {
      "vi": "Ngăn xếp (Stack) & Hàng đợi (Queue)",
      "en": "Stacks & Queues",
      "url": "./labs/stacks-and-queues.html"
    },
    {
      "vi": "Trực quan Thuật toán Sắp xếp nổi bọt",
      "en": "Bubble Sort Visualization",
      "url": "./labs/bubble-sort.html"
    },
    {
      "vi": "Bộ lọc Bloom (Bloom Filter)",
      "en": "Bloom Filter",
      "url": "./labs/bloom-filter.html"
    },
    {
      "vi": "Thuật toán Bao lồi (Graham Scan & Jarvis)",
      "en": "Convex Hull Algorithms",
      "url": "./labs/convex-hull-algorithms.html"
    },
    {
      "vi": "Nền tảng Lý thuyết Đồ thị",
      "en": "Graph Theory Fundamentals",
      "url": "./labs/graph-fundamentals.html"
    },
    {
      "vi": "Duyệt Đồ thị (BFS & DFS)",
      "en": "Graph Traversal (BFS & DFS)",
      "url": "./labs/graph-traversal.html"
    },
    {
      "vi": "Đường đi ngắn nhất (Dijkstra & A*)",
      "en": "Shortest Path (Dijkstra & A*)",
      "url": "./labs/shortest-path.html"
    },
    {
      "vi": "Luồng cực đại & Lát cắt cực tiểu (Max-Flow)",
      "en": "Network Flow & Min-Cut",
      "url": "./labs/network-flow.html"
    },
    {
      "vi": "Phân tích Mạng xã hội & PageRank",
      "en": "Social Network Analysis",
      "url": "./labs/social-network-analysis.html"
    }
  ]
},

  {
    "title": {
      "vi": "Logic & Cấu trúc rời rạc",
      "en": "Logic & Discrete Structures"
    },
    "items": [
      {
        "vi": "Đại số Boolean",
        "en": "Boolean Algebra",
        "url": "https://cs-visual-lab.vercel.app/modules/16-1-boolean"
      },
      {
        "vi": "Cổng logic",
        "en": "Logic Gates",
        "url": "https://cs-visual-lab.vercel.app/modules/1-1-logic-gates"
      },
      {
        "vi": "Cây (Trees)",
        "en": "Trees",
        "url": "https://cs-visual-lab.vercel.app/modules/4-4-trees"
      },
      {
        "vi": "Bảng băm",
        "en": "Hash Tables",
        "url": "https://cs-visual-lab.vercel.app/modules/4-3-hash-tables"
      },
      {
        "vi": "Bộ lọc Bloom",
        "en": "Bloom Filter",
        "url": "https://cs-visual-lab.vercel.app/modules/13-1-bloom"
      }
    ]
  },
  {
    "title": {
      "vi": "Đồ thị & Độ phức tạp",
      "en": "Graphs & Complexity"
    },
    "items": [
      {
        "vi": "Duyệt đồ thị (BFS/DFS)",
        "en": "Graph Traversal (BFS/DFS)",
        "url": "https://cs-visual-lab.vercel.app/modules/4-8-graph-traversal"
      },
      {
        "vi": "Đường đi ngắn nhất",
        "en": "Shortest Path",
        "url": "https://cs-visual-lab.vercel.app/modules/4-9-shortest-path"
      },
      {
        "vi": "Cây khung nhỏ nhất (MST)",
        "en": "Minimum Spanning Tree",
        "url": "https://cs-visual-lab.vercel.app/modules/4-10-mst"
      },
      {
        "vi": "Sắp xếp Topo",
        "en": "Topological Sort",
        "url": "https://cs-visual-lab.vercel.app/modules/4-11-topological-sort"
      },
      {
        "vi": "Quy hoạch động",
        "en": "Dynamic Programming",
        "url": "https://cs-visual-lab.vercel.app/modules/4-12-dynamic-programming"
      },
      {
        "vi": "Union-Find (DSU)",
        "en": "Union-Find (DSU)",
        "url": "https://cs-visual-lab.vercel.app/modules/4-13-union-find"
      },
      {
        "vi": "Độ phức tạp thuật toán",
        "en": "Algorithm Complexity",
        "url": "https://cs-visual-lab.vercel.app/modules/4-14-complexity"
      }
    ]
  }
];
  const btn = document.getElementById("btn-labs");
  const dialog = document.getElementById("labs-dialog");
  const closeBtn = document.getElementById("labs-close");
  const search = document.getElementById("labs-search");
  const tree = document.getElementById("labs-tree");
  const titleEl = document.getElementById("labs-title");
  const subEl = document.getElementById("labs-sub");
  const btnLang = document.getElementById("btn-lang");
  if (!btn || !dialog || !tree) return;

  function getLang() {
    try {
      const saved = localStorage.getItem(STORAGE_KEY);
      if (saved === "en" || saved === "vi") return saved;
    } catch (_) {}
    if (btnLang && btnLang.textContent.trim() === "VI") return "en";
    return "vi";
  }

  function render() {
    const lang = getLang();
    const q = (search && search.value || "").trim().toLowerCase();
    if (titleEl) titleEl.textContent = lang === "en" ? "Interactive Labs & Visualizers" : "Phòng thí nghiệm & Mô phỏng tương tác";
    if (subEl) subEl.textContent = lang === "en" ? "12 interactive simulations for logic, graphs, trees, and algorithms from CS Visual Lab." : "12 m\u00f4 ph\u1ecfng t\u01b0\u01a1ng t\u00e1c v\u1ec1 logic, \u0111\u1ed3 th\u1ecb, c\u00e2y v\u00e0 thu\u1eadt to\u00e1n t\u1eeb CS Visual Lab.";
    if (closeBtn) {
      closeBtn.textContent = lang === "en" ? "✕ Close" : "✕ Đóng";
      closeBtn.setAttribute("aria-label", lang === "en" ? "Close" : "Đóng");
    }
    if (search) search.placeholder = lang === "en" ? "Filter simulations..." : "Tìm nhanh mô phỏng...";

    let html = "";
    let count = 0;
    for (const g of GROUPS) {
      const filtered = g.items.filter((it) => {
        if (!q) return true;
        return it.vi.toLowerCase().includes(q) || it.en.toLowerCase().includes(q) || it.url.toLowerCase().includes(q);
      });
      if (!filtered.length) continue;
      count += filtered.length;
      html += '<div class="ov-group"><h3 class="ov-group-title">' + g.title[lang] + '</h3><div class="csvis-grid">';
      for (const it of filtered) {
        html += '<a class="csvis-card" href="' + it.url + '" target="_blank" rel="noopener noreferrer">' +
          '<span>' + it[lang] + '</span><span class="csvis-card-arrow" aria-hidden="true">↗</span></a>';
      }
      html += "</div></div>";
    }
    tree.innerHTML = count ? html : '<p class="csvis-empty">' + (lang === "en" ? "No matching labs." : "Không tìm thấy mô phỏng phù hợp.") + "</p>";
  }

  btn.addEventListener("click", () => {
    render();
    if (typeof dialog.showModal === "function") dialog.showModal();
    else dialog.setAttribute("open", "open");
    if (search) search.focus();
  });
  if (closeBtn) closeBtn.addEventListener("click", () => dialog.close());
  dialog.addEventListener("click", (e) => { if (e.target === dialog) dialog.close(); });
  if (search) search.addEventListener("input", render);
  if (btnLang) btnLang.addEventListener("click", () => setTimeout(render, 0));
})();
