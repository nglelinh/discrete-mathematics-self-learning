window.EXPLORE_CHAPTERS = {
  "01": {
    "vi": "Logic & Tập hợp",
    "en": "Logic & Sets"
  },
  "02": {
    "vi": "Tổ hợp & Số học",
    "en": "Combinatorics & Number Theory"
  },
  "03": {
    "vi": "Lý thuyết đồ thị & Thuật toán",
    "en": "Graph Theory & Algorithms"
  }
};

window.EXPLORE_NODES = {
  "overview": {
    "id": "overview",
    "level": 1,
    "parent": null,
    "scene": "overview",
    "children": [
      "logic-sets",
      "combinatorics",
      "graph-theory"
    ],
    "rel": [],
    "chapters": [
      "01",
      "02",
      "03"
    ],
    "title": {
      "vi": "Bản đồ Toán rời rạc & Thuật toán",
      "en": "Discrete Mathematics Concept Map"
    },
    "lead": {
      "vi": "Kết nối logic mệnh đề, lý thuyết tập hợp, tổ hợp đếm và lý thuyết đồ thị với thuật toán máy tính.",
      "en": "Connects propositional logic, set theory, combinatorics, and graph theory to computer algorithms."
    },
    "what": {
      "vi": "Toán rời rạc nghiên cứu các đối tượng hữu hạn hoặc đếm được — ngôn ngữ nền tảng của khoa học máy tính.",
      "en": "Discrete mathematics studies finite and countable structures — the native language of computer science."
    },
    "how": {
      "vi": "Từ quy tắc logic và quan hệ tương đương, ta mô hình hóa bài toán bằng đồ thị $G=(V,E)$ và giải bằng thuật toán $O(V+E)$ hoặc $O(E\\log V)$.",
      "en": "Models real problems using logic, counting, and graphs $G=(V,E)$, solved via $O(V+E)$ or $O(E\\log V)$ algorithms."
    },
    "why": {
      "vi": "Trực tiếp ứng dụng vào cấu trúc dữ liệu, mật mã, trình biên dịch và tối ưu tổ hợp.",
      "en": "Directly underpins data structures, cryptography, compilers, and combinatorial optimization."
    },
    "specs": [
      [
        {
          "vi": "Logic",
          "en": "Logic"
        },
        "Mệnh đề, vị từ, quy nạp toán học"
      ],
      [
        {
          "vi": "Đếm & Số",
          "en": "Counting & Number"
        },
        "$\\binom{n}{k}$, Dirichlet, modulo $n$"
      ],
      [
        {
          "vi": "Đồ thị",
          "en": "Graphs"
        },
        "BFS/DFS, Dijkstra, Kruskal/Prim, Topo"
      ]
    ],
    "fact": {
      "vi": "Mở ↗ CS Visual Lab để tương tác trực tiếp với BFS/DFS, Dijkstra, MST, Topological Sort và Union-Find.",
      "en": "Open ↗ CS Visual Lab to play interactively with BFS/DFS, Dijkstra, MST, Topological Sort, and Union-Find."
    }
  },
  "logic-sets": {
    "id": "logic-sets",
    "level": 2,
    "parent": "overview",
    "scene": "logic-sets",
    "children": [],
    "rel": [
      "combinatorics",
      "graph-theory"
    ],
    "chapters": [
      "01"
    ],
    "title": {
      "vi": "Logic, Tập hợp & Quan hệ",
      "en": "Logic, Sets & Relations"
    },
    "lead": {
      "vi": "Mọi câu lệnh điều kiện, truy vấn SQL và chứng minh đúng đắn chương trình đều bắt nguồn từ logic mệnh đề & tập hợp.",
      "en": "Every branch, SQL query, and correctness proof originates from propositional logic and set theory."
    },
    "what": {
      "vi": "Cung cấp luật biến đổi De Morgan, phép toán tập hợp ($\\cup, \\cap, \\setminus$) và quan hệ tương đương / thứ tự riêng phần.",
      "en": "Provides De Morgan laws, set operations ($\\cup, \\cap, \\setminus$), and equivalence / partial-order relations."
    },
    "how": {
      "vi": "Quy nạp mạnh chứng minh tính chất đúng với mọi $n$: $$P(0) \\land \\forall k\\,(P(k) \\Rightarrow P(k+1)) \\implies \\forall n\\, P(n)$$",
      "en": "Induction establishes properties for all $n$: $$P(0) \\land \\forall k\\,(P(k) \\Rightarrow P(k+1)) \\implies \\forall n\\, P(n)$$"
    },
    "why": {
      "vi": "Là nền tảng kiểm chứng thiết kế mạch số, hệ kiểu (type theory) và thuật toán đệ quy.",
      "en": "Underpins digital circuit design, type systems, and recursive algorithm proofs."
    },
    "specs": [
      [
        {
          "vi": "Luật De Morgan",
          "en": "De Morgan"
        },
        "$\\neg(P \\land Q) \\equiv \\neg P \\lor \\neg Q$"
      ],
      [
        {
          "vi": "Quan hệ",
          "en": "Relations"
        },
        "Phản xạ, đối xứng, bắc cầu"
      ]
    ],
    "fact": {
      "vi": "Hầu hết vòng lặp chương trình được chứng minh đúng bằng bất biến vòng lặp (một dạng quy nạp).",
      "en": "Loop correctness is proved via loop invariants — directly equivalent to induction."
    }
  },
  "combinatorics": {
    "id": "combinatorics",
    "level": 2,
    "parent": "overview",
    "scene": "combinatorics",
    "children": [],
    "rel": [
      "logic-sets",
      "graph-theory"
    ],
    "chapters": [
      "02"
    ],
    "title": {
      "vi": "Tổ hợp & Số học đồng dư",
      "en": "Combinatorics & Modular"
    },
    "lead": {
      "vi": "Đếm chính xác không gian trạng thái giúp đánh giá độ phức tạp và xác suất đụng độ băm.",
      "en": "Counting state spaces accurately bounds algorithm runtime and hash collision odds."
    },
    "what": {
      "vi": "Gồm hoán vị, tổ hợp, nguyên lý chuồng bồ câu (Dirichlet), hệ thức truy hồi tuyến tính và số học modulo.",
      "en": "Covers permutations, combinations, pigeonhole principle, recurrences, and modular arithmetic."
    },
    "how": {
      "vi": "Định lý nhị thức và số tổ hợp: $$(x+y)^n = \\sum_{k=0}^n \\binom{n}{k} x^{n-k} y^k$$",
      "en": "Binomial theorem: $$(x+y)^n = \\sum_{k=0}^n \\binom{n}{k} x^{n-k} y^k$$"
    },
    "why": {
      "vi": "Trực tiếp cung cấp công cụ giải quy hoạch động và thiết kế thuật toán RSA/băm.",
      "en": "Directly powers dynamic programming and modular cryptography."
    },
    "specs": [
      [
        {
          "vi": "Bồ câu (Dirichlet)",
          "en": "Pigeonhole"
        },
        "$n+1$ vật vào $n$ ngăn ⇒ $\\ge 2$ vật/ngăn"
      ],
      [
        {
          "vi": "Ước chung lớn nhất",
          "en": "GCD"
        },
        "Euclid: $O(\\log \\min(a,b))$"
      ]
    ],
    "fact": {
      "vi": "Nghịch lý ngày sinh giải thích vì sao va chạm bảng băm xảy ra sớm hơn trực giác rất nhiều.",
      "en": "The birthday paradox explains why hash collisions occur around $\\sqrt{N}$ inserts."
    }
  },
  "graph-theory": {
    "id": "graph-theory",
    "level": 2,
    "parent": "overview",
    "scene": "graph-theory",
    "children": [],
    "rel": [
      "logic-sets",
      "combinatorics"
    ],
    "chapters": [
      "03"
    ],
    "title": {
      "vi": "Đồ thị, Cây & Thuật toán",
      "en": "Graphs, Trees & Algorithms"
    },
    "lead": {
      "vi": "Đồ thị $G=(V,E)$ mô hình hóa mạng Internet, bản đồ giao thông, phụ thuộc công việc và mạng xã hội.",
      "en": "Graphs $G=(V,E)$ model networks, maps, build dependencies, and social connections."
    },
    "what": {
      "vi": "Bao gồm duyệt BFS/DFS, phát hiện chu trình, sắp xếp topo trên DAG, đường đi ngắn nhất Dijkstra và cây khung MST.",
      "en": "Covers BFS/DFS traversal, cycle detection, DAG topological sorting, Dijkstra shortest paths, and MSTs."
    },
    "how": {
      "vi": "Công thức bắt tay cho mọi đồ thị vô hướng: $$\\sum_{v \\in V} \\deg(v) = 2|E|$$",
      "en": "Handshaking lemma for undirected graphs: $$\\sum_{v \\in V} \\deg(v) = 2|E|$$"
    },
    "why": {
      "vi": "Nền tảng trực tiếp cho định tuyến mạng, tìm đường bản đồ và biên dịch phụ thuộc.",
      "en": "Directly drives routing, navigation, and dependency resolution."
    },
    "specs": [
      [
        {
          "vi": "BFS / DFS",
          "en": "BFS / DFS"
        },
        "$O(|V| + |E|)$"
      ],
      [
        {
          "vi": "Dijkstra (heap)",
          "en": "Dijkstra (heap)"
        },
        "$O((|V|+|E|)\\log|V|)$"
      ]
    ],
    "fact": {
      "vi": "Mọi cây $n$ đỉnh đều có đúng $n-1$ cạnh và duy nhất một đường đi giữa hai đỉnh bất kỳ.",
      "en": "Every tree with $n$ vertices has exactly $n-1$ edges and a unique path between any two nodes."
    }
  }
};
