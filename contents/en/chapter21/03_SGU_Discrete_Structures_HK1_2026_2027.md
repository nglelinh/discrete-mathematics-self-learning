---
layout: post
title: "Discrete Structures Exam — Semester 1, 2026–2027 (Handwritten Copy) — Saigon University"
chapter: "21"
order: 3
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

<p class="exam-note"><small>Language: <a href="{{ '/contents/chapter21/03_SGU_Cau_Truc_Roi_Rac_HK1_2026_2027/' | relative_url }}">Tiếng Việt</a> · <strong>English</strong></small></p>

Saigon University · Discrete Structures · Final exam of semester 1, academic year 2026–2027, handwritten copy of the exam (the image also shows handwritten work in the left margin) · 5 problems: logic and inference, bijective functions, combinatorics, recurrence relations and partial orders, Boolean functions and Karnaugh maps. The right part of the image contains the problems.

## 1. Original exam

<div class="exam-gallery exam-gallery-single">
<figure><a href="{{ site.baseurl }}/img/chapter21/sgu-cau-truc-roi-rac-hk1-2026-2027.jpg" target="_blank" rel="noopener"><img src="{{ site.baseurl }}/img/chapter21/sgu-cau-truc-roi-rac-hk1-2026-2027.jpg" alt="SGU Discrete Structures exam, semester 1, 2026–2027, handwritten copy" loading="lazy" width="606" height="701"></a><figcaption>Semester 1, 2026–2027 · handwritten copy</figcaption></figure>
</div>

<p class="exam-note"><small>Click the image to view it at full size. The handwritten work in the left margin contains some incorrect results (Problem 4b); the solutions below were checked independently.</small></p>

## 2. Answer table and lesson references

| Problem | Answer | Topic | Lesson reference |
|---:|:---|---|---|
| [Problem 1a](#g1) | $$s=1,\ r=1,\ p=0,\ q=0$$ | Truth values | [01-03]({{ '/contents/chapter01/01_03_Truth_Tables/' | relative_url }}) |
| [Problem 1b](#g1) | Valid inference | Rules of inference | [01-05]({{ '/contents/chapter01/01_05_Rules_of_Inference/' | relative_url }}) |
| [Problem 2a](#g2) | Bijective | Injective and surjective functions | [06-02]({{ '/contents/chapter06/06_02_Properties_of_Functions/' | relative_url }}) |
| [Problem 2b](#g2) | $$f(A)=\left\{\dfrac{20}{3},\dfrac{54}{5}\right\}$$ | Image of a subset | [06-02]({{ '/contents/chapter06/06_02_Properties_of_Functions/' | relative_url }}) |
| [Problem 3a](#g3) | $$924$$ | Combinations | [07-02]({{ '/contents/chapter07/07_02_Permutations_and_Combinations/' | relative_url }}) |
| [Problem 3b](#g3) | $$56$$ | Combinations | [07-02]({{ '/contents/chapter07/07_02_Permutations_and_Combinations/' | relative_url }}) |
| [Problem 4a](#g4) | $$a_n=2a_{n-1}$$, $$a_0=1$$ | Recurrence relations | [10-01]({{ '/contents/chapter10/10_01_Introduction_to_Recurrence_Relations/' | relative_url }}), [10-02]({{ '/contents/chapter10/10_02_Solving_Linear_Recurrence_Relations/' | relative_url }}) |
| [Problem 4b](#g4) | No minimum or maximum; $$\inf A=(2,1)$$; $$\sup A=(10,360)$$ | Partial orders | [05-03]({{ '/contents/chapter05/05_03_Equivalence_Relations_and_Partial_Orders/' | relative_url }}), [04-04]({{ '/contents/chapter04/04_04_Cartesian_Product_and_Ordered_Pairs/' | relative_url }}) |
| [Problem 5a](#g5) | $$\bar x y z\bar t+\bar x y z t+\bar y\,\bar z t+\bar y z t+x y\bar z t+x y z t$$ | Canonical disjunctive normal form | [13-02]({{ '/contents/chapter13/13_02_Boolean_Functions/' | relative_url }}), [01-04]({{ '/contents/chapter01/01_04_Logical_Equivalences_and_Normal_Forms/' | relative_url }}) |
| [Problem 5b](#g5) | $$f=x+\bar z$$ | Karnaugh map | [13-04]({{ '/contents/chapter13/13_04_Karnaugh_Maps/' | relative_url }}), [13-03]({{ '/contents/chapter13/13_03_Logic_Gates_and_Minimization/' | relative_url }}) |

## 3. Concise solutions by problem

Click a heading to open the solution. The full statements are in the original image above.

<details markdown="1" id="g1">
<summary>Problem 1: Truth values and rules of inference <span class="exam-refs">— Lessons: <a href="{{ '/contents/chapter01/01_03_Truth_Tables/' | relative_url }}">01-03</a>, <a href="{{ '/contents/chapter01/01_05_Rules_of_Inference/' | relative_url }}">01-05</a></span></summary>

- **a)** $$(s\wedge r)\to\big((p\to q)\to q\big)$$ is false only if $$s\wedge r$$ is true and $$(p\to q)\to q$$ is false ([01-03]({{ '/contents/chapter01/01_03_Truth_Tables/' | relative_url }})). The latter is false when $$p\to q$$ is true and $$q$$ is false, i.e. $$p$$ is false. Hence $$s=1,\ r=1,\ p=0,\ q=0$$.
- **b)** Premises: $$p\to(q\to r)$$, $$\neg q\to\neg p$$, $$p$$; conclusion $$r$$ ([01-05]({{ '/contents/chapter01/01_05_Rules_of_Inference/' | relative_url }})). From $$\neg q\to\neg p$$ and $$p$$ we get $$q$$ (modus tollens). From $$p$$ and $$p\to(q\to r)$$ we get $$q\to r$$; with $$q$$ we get $$r$$. The inference is valid.

</details>

<details markdown="1" id="g2">
<summary>Problem 2: Bijective function and image of a subset <span class="exam-refs">— Lessons: <a href="{{ '/contents/chapter06/06_02_Properties_of_Functions/' | relative_url }}">06-02</a>, <a href="{{ '/contents/chapter06/06_03_Inverse_Functions_and_Composition/' | relative_url }}">06-03</a></span></summary>

- **a)** $$f(x)=2e^{x}-e^{-x}+1$$, $$f'(x)=2e^{x}+e^{-x}>0$$, so $$f$$ is strictly increasing and injective ([06-02]({{ '/contents/chapter06/06_02_Properties_of_Functions/' | relative_url }})). $$f(\ln 2)=\tfrac92$$ and $$f(x)\to+\infty$$ as $$x\to+\infty$$; since $$f$$ is continuous, it attains every value in $$\left[\tfrac92,+\infty\right)$$ and is surjective. Hence $$f$$ is bijective.
- **b)** $$A=\{\ln 3,\ln 5\}$$. $$f(\ln 3)=\dfrac{20}{3}$$, $$f(\ln 5)=\dfrac{54}{5}$$. Thus $$f(A)=\left\{\dfrac{20}{3},\dfrac{54}{5}\right\}$$.

</details>

<details markdown="1" id="g3">
<summary>Problem 3: Combinations <span class="exam-refs">— Lessons: <a href="{{ '/contents/chapter07/07_02_Permutations_and_Combinations/' | relative_url }}">07-02</a></span></summary>

- **a)** $$E=\{1,2,\dots,12\}$$. Number of 6-element subsets: $$\binom{12}{6}=924$$ ([07-02]({{ '/contents/chapter07/07_02_Permutations_and_Combinations/' | relative_url }})).
- **b)** 6-element subsets whose least element is 4 must contain 4 and choose 5 elements from $$\{5,6,\dots,12\}$$ (8 elements): $$\binom{8}{5}=56$$.

</details>

<details markdown="1" id="g4">
<summary>Problem 4: Recurrence relation and partial order on $$\mathbb{N}\times\mathbb{N}$$ <span class="exam-refs">— Lessons: <a href="{{ '/contents/chapter10/10_01_Introduction_to_Recurrence_Relations/' | relative_url }}">10-01</a>, <a href="{{ '/contents/chapter10/10_02_Solving_Linear_Recurrence_Relations/' | relative_url }}">10-02</a>, <a href="{{ '/contents/chapter05/05_03_Equivalence_Relations_and_Partial_Orders/' | relative_url }}">05-03</a>, <a href="{{ '/contents/chapter04/04_04_Cartesian_Product_and_Ordered_Pairs/' | relative_url }}">04-04</a></span></summary>

- **a)** Let $$a_n$$ be the number of subsets of an $$n$$-element set. Adding the $$(n+1)$$-st element doubles the count, since each subset may or may not contain it: $$a_{n+1}=2a_n$$, $$a_0=1$$ ([10-01]({{ '/contents/chapter10/10_01_Introduction_to_Recurrence_Relations/' | relative_url }})). Solution: $$a_n=2^{n}$$ ([10-02]({{ '/contents/chapter10/10_02_Solving_Linear_Recurrence_Relations/' | relative_url }})).
- **b)** $$(a,b)\,R\,(c,d)\Leftrightarrow a\le c$$ and $$b\mid d$$ is a partial order on $$\mathbb{N}\times\mathbb{N}$$ ([05-03]({{ '/contents/chapter05/05_03_Equivalence_Relations_and_Partial_Orders/' | relative_url }})). For $$A=\{(2,8),(4,6),(7,9),(10,15)\}$$:
  - Lower bounds $$(x,y)$$: $$x\le 2$$ and $$y$$ divides $$8,6,9,15$$, so $$y=1$$. The greatest lower bound is $$(2,1)$$, hence $$\inf A=(2,1)$$.
  - Upper bounds $$(x,y)$$: $$x\ge 10$$ and $$y$$ is a common multiple of $$8,6,9,15$$, so $$360\mid y$$. The least upper bound is $$(10,360)$$, hence $$\sup A=(10,360)$$.
  - $$(2,1)\notin A$$ and $$(10,360)\notin A$$, so $$A$$ has neither a least nor a greatest element.

</details>

<details markdown="1" id="g5">
<summary>Problem 5: Canonical DNF and Karnaugh map <span class="exam-refs">— Lessons: <a href="{{ '/contents/chapter13/13_02_Boolean_Functions/' | relative_url }}">13-02</a>, <a href="{{ '/contents/chapter01/01_04_Logical_Equivalences_and_Normal_Forms/' | relative_url }}">01-04</a>, <a href="{{ '/contents/chapter13/13_04_Karnaugh_Maps/' | relative_url }}">13-04</a>, <a href="{{ '/contents/chapter13/13_03_Logic_Gates_and_Minimization/' | relative_url }}">13-03</a></span></summary>

- **a)** $$f(x,y,z,t)=\bar x y z+\bar y t+x y t$$. Expanding each product to all 4 variables ([13-02]({{ '/contents/chapter13/13_02_Boolean_Functions/' | relative_url }})) and removing duplicates gives 8 minterms:
  $$f=\bar x\,\bar y\,\bar z t+\bar x\,\bar y z t+\bar x y z\bar t+\bar x y z t+x\bar y\,\bar z t+x\bar y z t+x y\bar z t+x y z t.$$
- **b)** $$f=x\bar y+xyz+xy\bar z+\bar x y\bar z+\bar x\,\bar y\,\bar z$$ equals 1 at $$(x,y,z)=000, 010, 100, 101, 110, 111$$ and equals 0 only at $$001, 011$$. On the Karnaugh map ([13-04]({{ '/contents/chapter13/13_04_Karnaugh_Maps/' | relative_url }})), the four cells with $$z=0$$ together with the two cells $$xz=11$$ give $$f=\bar z+xz=x+\bar z$$.

</details>

</div>
