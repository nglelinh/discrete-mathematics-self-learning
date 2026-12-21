---
layout: post
title: "Discrete Mathematics 1A (MTH00043) Final Exam — Semester 1, 2026–2027 — University of Science, VNU-HCM"
chapter: "21"
order: 5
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
.exam-hasse { max-width: 520px; margin: 6px auto; }
.exam-hasse img { width: 100%; height: auto; display: block; }
@media (max-width: 560px) { .exam-gallery { grid-template-columns: 1fr; } }
</style>

<div class="exam-compact" markdown="1">

<p class="exam-note"><small>Language: <a href="{{ '/contents/chapter21/05_HCMUS_MTH00043_Toan_Roi_Rac_1A_HK1_2026_2027/' | relative_url }}">Tiếng Việt</a> · <strong>English</strong></small></p>

University of Science, VNU-HCM · Discrete Mathematics 1A (MTH00043) · Final exam, semester I, academic year 2026–2027, held on 18/12/2026 · 90 minutes, closed book · 6 problems: multinomial coefficients and constrained counting, nonhomogeneous recurrence, Euclidean algorithm and congruences, equivalence relation, partial order and Hasse diagram, counting divisors.

## 1. Original exam

<div class="exam-gallery exam-gallery-single">
<figure><a href="{{ site.baseurl }}/img/chapter21/hcmus-mth00043-toan-roi-rac-1a-hk1-2026-2027.png" target="_blank" rel="noopener"><img src="{{ site.baseurl }}/img/chapter21/hcmus-mth00043-toan-roi-rac-1a-hk1-2026-2027.png" alt="Final exam Discrete Mathematics 1A MTH00043, University of Science VNU-HCM, semester 1 2026–2027" loading="lazy" width="463" height="636"></a><figcaption>MTH00043 · 18/12/2026</figcaption></figure>
</div>

<small>Click the image to view it at full size. The exam is in Vietnamese. In the photo, pen marks partly cover the expression in Problem 1a; the printed expression reads $$(2x+x^2-y+3z)^8$$.</small>

## 2. Answer table and lesson references

| Problem | Answer | Topic | Lesson references |
|---:|:---|---|---|
| [1a](#g1) | $$120960$$ | Multinomial theorem | [07-05]({{ '/contents/chapter07/07_05_Generalized_Permutations_and_Combinations/' | relative_url }}) |
| [1b](#g1) | $$1800$$ | Combinations, integer solutions with lower bounds | [07-02]({{ '/contents/chapter07/07_02_Permutations_and_Combinations/' | relative_url }}), [07-05]({{ '/contents/chapter07/07_05_Generalized_Permutations_and_Combinations/' | relative_url }}) |
| [2](#g2) | $$a_n=(n^2+n+3)\,2^n+2\cdot 5^n$$ | Nonhomogeneous linear recurrence | [10-02]({{ '/contents/chapter10/10_02_Solving_Linear_Recurrence_Relations/' | relative_url }}), [10-03]({{ '/contents/chapter10/10_03_Nonhomogeneous_Recurrences/' | relative_url }}) |
| [3a](#g3) | $$d=6=156\cdot 3+42\cdot(-11)$$ | Euclidean algorithm | [15-01]({{ '/contents/chapter15/15_01_Divisibility_and_Primes/' | relative_url }}) |
| [3b](#g3) | $$26$$ values of $$\overline m$$; $$\overline x\in\{\overline 8,\overline{34},\overline{60},\overline{86},\overline{112},\overline{138}\}$$ | Linear congruences | [15-02]({{ '/contents/chapter15/15_02_Modular_Arithmetic/' | relative_url }}) |
| [4](#g4) | $$\mathcal R$$ is an equivalence relation; $$A/\mathcal R=\big\{\{-5,-3,-2,-1\},\{0\},\{1,2,4,6\}\big\}$$ | Equivalence relations, partitions | [05-02]({{ '/contents/chapter05/05_02_Properties_of_Relations/' | relative_url }}), [05-03]({{ '/contents/chapter05/05_03_Equivalence_Relations_and_Partial_Orders/' | relative_url }}) |
| [5](#g5) | Minimal $$\{1,2,3\}$$; maximal $$\{15,35,70\}$$ | Partial orders, Hasse diagrams | [05-03]({{ '/contents/chapter05/05_03_Equivalence_Relations_and_Partial_Orders/' | relative_url }}), [15-01]({{ '/contents/chapter15/15_01_Divisibility_and_Primes/' | relative_url }}) |
| [6](#g6) | $$260$$ | Number of divisors, constrained counting | [15-01]({{ '/contents/chapter15/15_01_Divisibility_and_Primes/' | relative_url }}), [07-01]({{ '/contents/chapter07/07_01_Addition_and_Multiplication_Principles/' | relative_url }}) |

## 3. Concise solutions by problem

Click a problem heading to open its solution. The full statements are in the original image above.

<details markdown="1" id="g1">
<summary>Problem 1: Coefficient in a multinomial expansion and counting cakes <span class="exam-refs">— Lessons: <a href="{{ '/contents/chapter07/07_05_Generalized_Permutations_and_Combinations/' | relative_url }}">07-05</a>, <a href="{{ '/contents/chapter07/07_02_Permutations_and_Combinations/' | relative_url }}">07-02</a></span></summary>

- **a)** By the multinomial theorem, the general term of $$(2x+x^2-y+3z)^8$$ with exponents $$i,j,k,m$$ satisfying $$i+j+k+m=8$$ is
  $$\dfrac{8!}{i!\,j!\,k!\,m!}(2x)^i(x^2)^j(-y)^k(3z)^m$$
  ([07-05]({{ '/contents/chapter07/07_05_Generalized_Permutations_and_Combinations/' | relative_url }})). For $$x^3y^2z^3$$ we need $$k=2$$, $$m=3$$, $$i+2j=3$$ and $$i+j=8-2-3=3$$, hence $$j=0$$ and $$i=3$$. The coefficient is
  $$\dfrac{8!}{3!\,0!\,2!\,3!}\cdot 2^3\cdot(-1)^2\cdot 3^3=560\cdot 8\cdot 27=120960.$$
- **b)** Choose 4 types out of 6: $$\binom{6}{4}=15$$ ways ([07-02]({{ '/contents/chapter07/07_02_Permutations_and_Combinations/' | relative_url }})). For the chosen types, let $$x_1,\dots,x_4$$ be the numbers of cakes of each type. Then $$x_1+x_2+x_3+x_4=15$$ with $$x_t\ge 2$$. Setting $$x_t=y_t+2$$ gives $$y_1+\dots+y_4=7$$ with $$y_t\ge 0$$, which has $$\binom{7+4-1}{3}=\binom{10}{3}=120$$ solutions ([07-05]({{ '/contents/chapter07/07_05_Generalized_Permutations_and_Combinations/' | relative_url }})). Hence there are $$15\cdot 120=1800$$ ways.

</details>

<details markdown="1" id="g2">
<summary>Problem 2: Nonhomogeneous linear recurrence <span class="exam-refs">— Lessons: <a href="{{ '/contents/chapter10/10_02_Solving_Linear_Recurrence_Relations/' | relative_url }}">10-02</a>, <a href="{{ '/contents/chapter10/10_03_Nonhomogeneous_Recurrences/' | relative_url }}">10-03</a></span></summary>

- The characteristic equation $$r^2-7r+10=0$$ has roots $$r=2$$ and $$r=5$$, so the homogeneous solution is $$a_n^{(h)}=\alpha\,2^n+\beta\,5^n$$ ([10-02]({{ '/contents/chapter10/10_02_Solving_Linear_Recurrence_Relations/' | relative_url }})).
- The right-hand side $$(5-3n)2^n$$ has base $$2$$, a characteristic root, so a particular solution has the form $$a_n^{(p)}=n(An+B)2^n=(An^2+Bn)2^n$$ ([10-03]({{ '/contents/chapter10/10_03_Nonhomogeneous_Recurrences/' | relative_url }})). Substituting into the recurrence gives
  $$(An^2+Bn)-\tfrac{7}{2}\big(A(n-1)^2+B(n-1)\big)+\tfrac{10}{4}\big(A(n-2)^2+B(n-2)\big)=5-3n,$$
  which simplifies to $$-3An+\tfrac{13}{2}A-\tfrac{3}{2}B=5-3n$$. Hence $$A=1$$, $$B=1$$, and $$a_n^{(p)}=(n^2+n)2^n$$.
- The general solution is $$a_n=(n^2+n+\alpha)2^n+\beta\,5^n$$. From $$a_0=5$$: $$\alpha+\beta=5$$; from $$a_1=20$$: $$2(2+\alpha)+5\beta=20$$. Thus $$\beta=2$$, $$\alpha=3$$.
- Therefore $$a_n=(n^2+n+3)\,2^n+2\cdot 5^n$$. Computing directly from the recurrence gives $$a_2=86$$, $$a_3=370$$, $$a_4=1618$$, which agree with the formula.

</details>

<details markdown="1" id="g3">
<summary>Problem 3: Euclidean algorithm and linear congruences <span class="exam-refs">— Lessons: <a href="{{ '/contents/chapter15/15_01_Divisibility_and_Primes/' | relative_url }}">15-01</a>, <a href="{{ '/contents/chapter15/15_02_Modular_Arithmetic/' | relative_url }}">15-02</a></span></summary>

- **a)** Euclidean algorithm ([15-01]({{ '/contents/chapter15/15_01_Divisibility_and_Primes/' | relative_url }})):
  $$156=3\cdot 42+30,\quad 42=1\cdot 30+12,\quad 30=2\cdot 12+6,\quad 12=2\cdot 6+0.$$
  So $$d=6$$. Back-substitution:
  $$6=30-2\cdot 12=30-2(42-30)=3\cdot 30-2\cdot 42=3(156-3\cdot 42)-2\cdot 42=3\cdot 156-11\cdot 42.$$
  Hence $$a=3$$, $$b=-11$$ (one pair; in general $$a=3+7t$$, $$b=-11-26t$$).
- **b)** The equation $$42\overline x=\overline m$$ has a solution in $$\mathbb Z_{156}$$ if and only if $$\gcd(42,156)=6$$ divides $$m$$ ([15-02]({{ '/contents/chapter15/15_02_Modular_Arithmetic/' | relative_url }})). There are $$156/6=26$$ such values $$\overline m$$ in $$\mathbb Z_{156}$$: $$\overline 0,\overline 6,\dots,\overline{150}$$.
- For $$\overline m=\overline{24}$$: $$42x\equiv 24\pmod{156}$$ is equivalent to $$7x\equiv 4\pmod{26}$$. The inverse of $$7$$ modulo $$26$$ is $$15$$, since $$7\cdot 15=105\equiv 1$$, so $$x\equiv 60\equiv 8\pmod{26}$$. The six solutions modulo $$156$$ are
  $$\overline x\in\{\overline 8,\ \overline{34},\ \overline{60},\ \overline{86},\ \overline{112},\ \overline{138}\}.$$

</details>

<details markdown="1" id="g4">
<summary>Problem 4: Equivalence relation and partition <span class="exam-refs">— Lessons: <a href="{{ '/contents/chapter05/05_02_Properties_of_Relations/' | relative_url }}">05-02</a>, <a href="{{ '/contents/chapter05/05_03_Equivalence_Relations_and_Partial_Orders/' | relative_url }}">05-03</a></span></summary>

- **a)** For every $$x\in A$$ we have $$x=x$$, so $$x\,\mathcal R\,x$$: reflexive. If $$x\,\mathcal R\,y$$, then $$xy>0$$ or $$x=y$$, hence $$yx>0$$ or $$y=x$$, so $$y\,\mathcal R\,x$$: symmetric ([05-02]({{ '/contents/chapter05/05_02_Properties_of_Relations/' | relative_url }})).
  For transitivity, assume $$x\,\mathcal R\,y$$ and $$y\,\mathcal R\,z$$. If $$x=y$$ or $$y=z$$, then $$x\,\mathcal R\,z$$ is immediate. Otherwise $$xy>0$$ and $$yz>0$$, so $$x,y$$ have the same sign and $$y,z$$ have the same sign; thus $$x,z$$ are nonzero with the same sign, i.e. $$xz>0$$. Hence $$\mathcal R$$ is transitive and an equivalence relation.
- **b)** Two nonzero elements are related if and only if they have the same sign; $$0$$ is related only to itself ([05-03]({{ '/contents/chapter05/05_03_Equivalence_Relations_and_Partial_Orders/' | relative_url }})). The equivalence classes are
  $$[-5]=\{-5,-3,-2,-1\},\qquad [0]=\{0\},\qquad [1]=\{1,2,4,6\}.$$
  These three classes are pairwise disjoint and their union is $$A$$, so they form a partition of $$A$$.

</details>

<details markdown="1" id="g5">
<summary>Problem 5: Partial order on the divisors of 70 <span class="exam-refs">— Lessons: <a href="{{ '/contents/chapter05/05_03_Equivalence_Relations_and_Partial_Orders/' | relative_url }}">05-03</a>, <a href="{{ '/contents/chapter15/15_01_Divisibility_and_Primes/' | relative_url }}">15-01</a></span></summary>

- If $$x\,\mathcal S\,y$$, then $$y=kx$$ with $$\gcd(k,6)=1$$, so $$k$$ has only $$5$$ and $$7$$ as prime factors. Thus $$x$$ and $$y$$ have the same $$\{2,3\}$$-part, i.e. the same exponents of $$2$$ and of $$3$$ in their prime factorizations ([15-01]({{ '/contents/chapter15/15_01_Divisibility_and_Primes/' | relative_url }})). By this part, $$B$$ splits into three groups: $$\{1,5,7,35\}$$, $$\{2,10,14,70\}$$, $$\{3,15\}$$; elements from different groups are incomparable.
- **a)** Within each group the relation is divisibility. The covering pairs are $$1\prec 5$$, $$1\prec 7$$, $$5\prec 35$$, $$7\prec 35$$; $$2\prec 10$$, $$2\prec 14$$, $$10\prec 70$$, $$14\prec 70$$; $$3\prec 15$$. The Hasse diagram ([05-03]({{ '/contents/chapter05/05_03_Equivalence_Relations_and_Partial_Orders/' | relative_url }})) consists of two diamonds and one edge:

<div class="exam-hasse"><img src="{{ site.baseurl }}/img/chapter21/hcmus-mth00043-hasse-en.svg" alt="Hasse diagram of (B, S) consisting of two diamonds and one edge" loading="lazy" width="520" height="250"></div>

- **b)** A minimal element has no strictly smaller element: $$\{1,2,3\}$$. A maximal element has no strictly larger element: $$\{15,35,70\}$$.

</details>

<details markdown="1" id="g6">
<summary>Problem 6: Counting divisors with divisibility conditions <span class="exam-refs">— Lessons: <a href="{{ '/contents/chapter15/15_01_Divisibility_and_Primes/' | relative_url }}">15-01</a>, <a href="{{ '/contents/chapter07/07_01_Addition_and_Multiplication_Principles/' | relative_url }}">07-01</a></span></summary>

- Every positive divisor of $$N=2^8\cdot 3^6\cdot 5^5\cdot 7^4$$ has the form $$d=2^a\,3^b\,5^c\,7^e$$ with $$0\le a\le 8$$, $$0\le b\le 6$$, $$0\le c\le 5$$, $$0\le e\le 4$$ ([15-01]({{ '/contents/chapter15/15_01_Divisibility_and_Primes/' | relative_url }})).
- We have $$126=2\cdot 3^2\cdot 7$$ and $$140=2^2\cdot 5\cdot 7$$. The condition $$126\mid d$$ means $$a\ge 1$$, $$b\ge 2$$, $$e\ge 1$$. The condition $$140\nmid d$$ means that $$a\ge 2$$, $$c\ge 1$$, $$e\ge 1$$ do not hold simultaneously; since $$e\ge 1$$ already holds, this is equivalent to $$a=1$$ or $$c=0$$.
- Count by the sum and product rules ([07-01]({{ '/contents/chapter07/07_01_Addition_and_Multiplication_Principles/' | relative_url }})), with $$b\in\{2,\dots,6\}$$ (5 values) and $$e\in\{1,\dots,4\}$$ (4 values):
  - $$a=1$$: $$c\in\{0,\dots,5\}$$ (6 values), giving $$1\cdot 5\cdot 6\cdot 4=120$$;
  - $$c=0$$ and $$a\ge 2$$: $$a\in\{2,\dots,8\}$$ (7 values), giving $$7\cdot 5\cdot 1\cdot 4=140$$.
- The two cases are disjoint, so there are $$120+140=260$$ divisors.

</details>

</div>
