---
layout: post
title: "Graph Theory Final Exam (841310) — Exam 01, Semester 1, 2024–2025 — Saigon University"
chapter: "21"
order: 4
lang: en
categories: chapter21-en
---

<style>
.exam-compact { font-size: 0.97em; }
.exam-compact h2 { margin: 1.1em 0 0.4em; font-size: 1.25em; }
.exam-compact p, .exam-compact ul { margin: 0.3em 0; }
.exam-gallery { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; margin: 6px 0; }
.exam-gallery.exam-gallery-single { grid-template-columns: minmax(0, 620px); justify-content: center; }
.exam-gallery figure { margin: 0; text-align: center; }
.exam-gallery img { width: 100%; height: auto; border: 1px solid #d0d7de; border-radius: 4px; display: block; }
.exam-gallery figcaption { font-size: 0.85em; color: #57606a; margin-top: 2px; }
.exam-compact table { font-size: 0.92em; margin: 6px 0; }
.exam-compact th, .exam-compact td { padding: 2px 8px; }
.exam-compact details { border: 1px solid #d0d7de; border-radius: 6px; padding: 4px 10px; margin: 6px 0; }
.exam-compact details[open] { background: #fafbfc; }
.exam-compact summary { cursor: pointer; font-weight: 600; padding: 2px 0; }
.exam-compact summary .exam-refs { font-weight: 400; font-size: 0.9em; color: #57606a; }
.exam-compact details > ul { padding-left: 1.2em; }
.exam-compact details li { margin: 0.35em 0; }
.exam-compact details li > ul { margin: 0.1em 0; }
@media (max-width: 560px) { .exam-gallery { grid-template-columns: 1fr; } }
</style>

<div class="exam-compact" markdown="1">

<p class="exam-note"><small>Language: <a href="{{ '/contents/chapter21/04_SGU_Ly_Thuyet_Do_Thi_HK1_2024_2025_De01/' | relative_url }}">Tiếng Việt</a> · <strong>English</strong></small></p>

Saigon University · Graph Theory (841310) · Final exam no. 01, semester 1, academic year 2024–2025 · 90 minutes · 5 problems (2 points each). The problems and the three figures are in the original image below.

## 1. Original exam

<div class="exam-gallery exam-gallery-single">
<figure><a href="{{ site.baseurl }}/img/chapter21/sgu-841310-ly-thuyet-do-thi-hk1-2024-2025-de01.jpg" target="_blank" rel="noopener"><img src="{{ site.baseurl }}/img/chapter21/sgu-841310-ly-thuyet-do-thi-hk1-2024-2025-de01.jpg" alt="SGU Graph Theory exam 01, semester 1, 2024–2025" loading="lazy" width="454" height="634"></a><figcaption>Exam 01 · Semester 1, 2024–2025</figcaption></figure>
</div>

<p class="exam-note"><small>Click the image to view it at full size.</small></p>

## 2. Answer table and lesson references

| Problem | Answer | Topic | Lesson reference |
|---:|:---|---|---|
| [Problem 1a](#g1) | $$14$$ vertices | Handshaking lemma | [12-01]({{ '/contents/chapter12/12_01_Introduction_to_Graphs/' | relative_url }}) |
| [Problem 1b](#g1) | $$9$$ vertices | Handshaking lemma | [12-01]({{ '/contents/chapter12/12_01_Introduction_to_Graphs/' | relative_url }}) |
| [Problem 2a](#g2) | Proof by contradiction | Connectivity | [12-03]({{ '/contents/chapter12/12_03_Paths_Cycles_and_Connectivity/' | relative_url }}), [03-02]({{ '/contents/chapter03/03_02_Proof_by_Contradiction/' | relative_url }}) |
| [Problem 2b](#g2) | Yes, by Dirac's theorem; one cycle: $$a\,b\,c\,d\,e\,h\,g\,f\,a$$ | Hamiltonian graphs | [12-04]({{ '/contents/chapter12/12_04_Euler_Hamilton_and_Graph_Traversal/' | relative_url }}) |
| [Problem 3](#g3) | Weight $$12$$; edges $$46,\ 12,\ 35,\ 34,\ 23$$ | Minimum spanning tree, Kruskal | [16-03]({{ '/contents/chapter16/16_03_Spanning_Trees_and_MST/' | relative_url }}) |
| [Problem 4](#g4) | From 6 to 1: $$6\to 3\to 2\to 1$$, weight $$10$$ | Dijkstra | [17-01]({{ '/contents/chapter17/17_01_Shortest_Path_and_Dijkstra/' | relative_url }}) |
| [Problem 5](#g5) | Maximum flow $$10$$; minimum cut $$S=\{s,a,b\}$$, $$T=\{c,d,t\}$$ | Max flow, min cut (only matching is covered in the course) | [17-03]({{ '/contents/chapter17/17_03_Graph_Coloring_and_Matching/' | relative_url }}), [12-01]({{ '/contents/chapter12/12_01_Introduction_to_Graphs/' | relative_url }}) |

## 3. Concise solutions by problem

Click a heading to open the solution. The full statements are in the original image above.

<details markdown="1" id="g1">
<summary>Problem 1: Number of vertices of a simple graph <span class="exam-refs">— Lessons: <a href="{{ '/contents/chapter12/12_01_Introduction_to_Graphs/' | relative_url }}">12-01</a></span></summary>

- **a)** The sum of degrees is twice the number of edges ([12-01]({{ '/contents/chapter12/12_01_Introduction_to_Graphs/' | relative_url }})): $$3n=2\cdot 21=42$$, so $$n=14$$.
- **b)** Let $$n$$ be the number of vertices. The sum of degrees is $$3\cdot 4+3(n-3)=3n+3=2\cdot 15=30$$, so $$n=9$$.

</details>

<details markdown="1" id="g2">
<summary>Problem 2: Connectivity and Hamiltonian graphs <span class="exam-refs">— Lessons: <a href="{{ '/contents/chapter12/12_03_Paths_Cycles_and_Connectivity/' | relative_url }}">12-03</a>, <a href="{{ '/contents/chapter03/03_02_Proof_by_Contradiction/' | relative_url }}">03-02</a>, <a href="{{ '/contents/chapter12/12_04_Euler_Hamilton_and_Graph_Traversal/' | relative_url }}">12-04</a></span></summary>

- **a)** Suppose $$G$$ is disconnected ([03-02]({{ '/contents/chapter03/03_02_Proof_by_Contradiction/' | relative_url }})). Some connected component has $$k\le \lfloor n/2\rfloor$$ vertices. A vertex $$v$$ of this component is adjacent only to vertices of the component, so $$\deg v\le k-1\le \tfrac{n}{2}-1<\tfrac{n-1}{2}$$, contradicting the hypothesis that every degree is at least $$\tfrac{n-1}{2}$$ ([12-03]({{ '/contents/chapter12/12_03_Paths_Cycles_and_Connectivity/' | relative_url }})). Hence $$G$$ is connected.
- **b)** The graph has 8 vertices $$a,b,c,d,e,f,g,h$$ with degrees $$\deg a=\deg e=4$$, $$\deg b=\deg c=\deg d=\deg h=5$$, $$\deg f=\deg g=6$$. All degrees are $$\ge 4=\tfrac{n}{2}$$, so by Dirac's theorem the graph is Hamiltonian ([12-04]({{ '/contents/chapter12/12_04_Euler_Hamilton_and_Graph_Traversal/' | relative_url }})). One Hamiltonian cycle: $$a-b-c-d-e-h-g-f-a$$.

</details>

<details markdown="1" id="g3">
<summary>Problem 3: Minimum spanning tree by Kruskal's algorithm <span class="exam-refs">— Lessons: <a href="{{ '/contents/chapter16/16_03_Spanning_Trees_and_MST/' | relative_url }}">16-03</a></span></summary>

- Edges of $$G$$: $$12{:}2,\ 13{:}7,\ 14{:}10,\ 23{:}4,\ 24{:}9,\ 34{:}3,\ 35{:}2,\ 36{:}4,\ 45{:}6,\ 46{:}1,\ 56{:}3$$.
- Consider edges by increasing weight and accept an edge if it creates no cycle ([16-03]({{ '/contents/chapter16/16_03_Spanning_Trees_and_MST/' | relative_url }})):
  1. $$46$$ (1): accept.
  2. $$12$$ (2): accept.
  3. $$35$$ (2): accept.
  4. $$34$$ (3): accept.
  5. $$56$$ (3): reject, since $$3,5,4,6$$ are already connected.
  6. $$23$$ (4): accept. Now $$5$$ edges are chosen.
- The tree consists of $$46, 12, 35, 34, 23$$ with weight $$1+2+2+3+4=12$$.

</details>

<details markdown="1" id="g4">
<summary>Problem 4: Shortest paths by Dijkstra's algorithm <span class="exam-refs">— Lessons: <a href="{{ '/contents/chapter17/17_01_Shortest_Path_and_Dijkstra/' | relative_url }}">17-01</a></span></summary>

- The drawing of $$G$$ shows no arrows on the edges, so $$G$$ is treated as an undirected weighted graph. Dijkstra labels $$(\ell,\text{predecessor})$$ from vertex 6 ([17-01]({{ '/contents/chapter17/17_01_Shortest_Path_and_Dijkstra/' | relative_url }})):

| Step | Settled | 1 | 2 | 3 | 4 | 5 |
|---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 0 | 6 | $$\infty$$ | $$\infty$$ | $$4,\ 6$$ | $$1,\ 6$$ | $$3,\ 6$$ |
| 1 | 4 | $$11,\ 4$$ | $$10,\ 4$$ | $$4,\ 6$$ | — | $$3,\ 6$$ |
| 2 | 5 | $$11,\ 4$$ | $$10,\ 4$$ | $$4,\ 6$$ | — | — |
| 3 | 3 | $$11,\ 4$$ | $$8,\ 3$$ | — | — | — |
| 4 | 2 | $$10,\ 2$$ | — | — | — | — |

- Distances from 6: to 1 is 10, to 2 is 8, to 3 is 4, to 4 is 1, to 5 is 3.
- Shortest path from 6 to 1: $$6\to 3\to 2\to 1$$, weight $$4+4+2=10$$.

</details>

<details markdown="1" id="g5">
<summary>Problem 5: Maximum flow and minimum cut <span class="exam-refs">— Lessons: <a href="{{ '/contents/chapter17/17_03_Graph_Coloring_and_Matching/' | relative_url }}">17-03</a>, <a href="{{ '/contents/chapter12/12_01_Introduction_to_Graphs/' | relative_url }}">12-01</a></span></summary>

- Arcs and capacities: $$s a{:}6,\ s c{:}3,\ s b{:}5,\ a c{:}1,\ a t{:}3,\ b c{:}1,\ b d{:}2,\ c t{:}7,\ c d{:}9,\ d t{:}5$$.
- Augment along: $$s\text{-}a\text{-}t$$ (+3), $$s\text{-}c\text{-}t$$ (+3), $$s\text{-}a\text{-}c\text{-}t$$ (+1), $$s\text{-}b\text{-}c\text{-}t$$ (+1), $$s\text{-}b\text{-}d\text{-}t$$ (+2). The total flow is $$10$$.
- The cut $$S=\{s,a,b\}$$, $$T=\{c,d,t\}$$ has forward arcs $$sc,\ ac,\ at,\ bc,\ bd$$ with total capacity $$3+1+3+1+2=10$$. By the max-flow min-cut theorem, the maximum flow is $$10$$ and this cut is minimum.

</details>

</div>
