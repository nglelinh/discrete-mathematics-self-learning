---
layout: post
title: "NEU Discrete Mathematics Written Exam VLVH2 (20 May 2024)"
chapter: "21"
order: 1
lang: en
permalink: /contents/en/chapter21/01_NEU_Discrete_Math_VLVH2_2024/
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

<p class="exam-note"><small>Language: <a href="{{ '/contents/chapter21/01_NEU_Toan_roi_rac_VLVH2_2024/' | relative_url }}">Tiếng Việt</a> · <strong>English</strong></small></p>

National Economics University, School of Technology · Discrete Mathematics · Part-time programme (VLVH), exam VLVH2 · 20 May 2024 · 60 minutes · 4 free-response questions: combinatorics, recurrence relation, induction, Dijkstra's algorithm (original in Vietnamese). The problems are in the original image below; the solutions keep only the main steps.

## 1. Original exam

<div class="exam-gallery exam-gallery-single">
<figure><a href="{{ site.baseurl }}/img/chapter21/neu-trr-vlvh2-2024-p1.jpg" target="_blank" rel="noopener"><img src="{{ site.baseurl }}/img/chapter21/neu-trr-vlvh2-2024-p1.jpg" alt="Discrete Mathematics exam VLVH2, 20 May 2024" loading="lazy" width="1240" height="1755"></a><figcaption>Exam VLVH2 · 20 May 2024</figcaption></figure>
</div>

<p class="exam-note"><small>Click the image to view it at full size.</small></p>

**Problems (translation).**

1. (2 points) A password consists of 9 pairwise distinct characters chosen from $$\{a,b,c,d,e,0,1,2,3,4,5,6,\$,\#\}$$. It always starts with a letter, contains all 7 digits, and contains at least one special character $$\$$ or $$\#$$. How many such passwords are there?
2. (3 points) A sequence $$\{U_n\}$$ satisfies $$U_1=2$$, $$U_2=3$$ and $$U_n=5U_{n-1}-6U_{n-2}$$. Find a closed formula for $$U_n$$ in terms of $$n$$.
3. (2 points) Prove by mathematical induction: $$1+2+3+\dots+n=\dfrac{n(n+1)}{2}$$.
4. (3 points) Use Dijkstra's algorithm to find a shortest path from $$V_1$$ to $$V_5$$ in the weighted graph shown in the image.

## 2. Answer key and lesson references

| Question | Main result | Topic | Lesson reference |
|---:|---|---|---|
| [Q 1](#g1) | $$5\cdot 2\cdot 8! = 403\,200$$ | Counting passwords with constraints | [07-01]({{ '/contents/chapter07/07_01_Addition_and_Multiplication_Principles/' | relative_url }}), [07-02]({{ '/contents/chapter07/07_02_Permutations_and_Combinations/' | relative_url }}) |
| [Q 2](#g2) | $$U_n=3\cdot 2^{n-1}-3^{n-1}$$ | Second-order linear homogeneous recurrence | [10-02]({{ '/contents/chapter10/10_02_Solving_Linear_Recurrence_Relations/' | relative_url }}) |
| [Q 3](#g3) | True for every $$n\ge 1$$ | Mathematical induction | [03-03]({{ '/contents/chapter03/03_03_Mathematical_Induction/' | relative_url }}) |
| [Q 4](#g4) | Length $$9$$; $$V_1\to V_2\to V_5$$ | Dijkstra's algorithm | [17-01]({{ '/contents/chapter17/17_01_Shortest_Path_and_Dijkstra/' | relative_url }}) |

The course lessons are written in Vietnamese; the lesson numbers match the Vietnamese exam page.

## 3. Concise solutions by question

Click a question heading to open its solution. See the original image above for the full problems.

<details markdown="1" id="g1">
<summary>Question 1: Counting passwords <span class="exam-refs">— Lessons: <a href="{{ '/contents/chapter07/07_01_Addition_and_Multiplication_Principles/' | relative_url }}">07-01</a>, <a href="{{ '/contents/chapter07/07_02_Permutations_and_Combinations/' | relative_url }}">07-02</a></span></summary>

- The alphabet has 5 letters $$\{a,b,c,d,e\}$$, 7 digits $$\{0,\dots,6\}$$ and 2 special characters $$\{\$,\#\}$$. A password has 9 pairwise distinct characters and contains all 7 digits, so the other 2 characters come from the 7 non-digit characters.
- The first character is a letter, so at least one of the 2 extra characters is a letter; the requirement of at least one special character excludes two letters. Hence the 2 extra characters are exactly one letter and one special character: $$5\cdot 2$$ choices ([07-01]({{ '/contents/chapter07/07_01_Addition_and_Multiplication_Principles/' | relative_url }})).
- The first position holds the chosen letter; the remaining 8 positions are permutations of the 7 digits and the special character: $$8!$$ ([07-02]({{ '/contents/chapter07/07_02_Permutations_and_Combinations/' | relative_url }})).
- Therefore there are $$5\cdot 2\cdot 8! = 403\,200$$ passwords.

</details>

<details markdown="1" id="g2">
<summary>Question 2: Recurrence $$U_n=5U_{n-1}-6U_{n-2}$$ <span class="exam-refs">— Lessons: <a href="{{ '/contents/chapter10/10_02_Solving_Linear_Recurrence_Relations/' | relative_url }}">10-02</a></span></summary>

- The characteristic equation $$r^2-5r+6=0$$ has roots $$r=2$$, $$r=3$$, so $$U_n=A\cdot 2^n+B\cdot 3^n$$ ([10-02]({{ '/contents/chapter10/10_02_Solving_Linear_Recurrence_Relations/' | relative_url }})).
- Initial conditions: $$2A+3B=2$$, $$4A+9B=3$$. Hence $$B=-\tfrac13$$, $$A=\tfrac32$$.
- Thus $$U_n=\dfrac{3}{2}\cdot 2^n-\dfrac{1}{3}\cdot 3^n=3\cdot 2^{n-1}-3^{n-1}$$. Check: $$U_3=3$$, $$U_4=-3$$, consistent with the recurrence.

</details>

<details markdown="1" id="g3">
<summary>Question 3: Induction for $$1+2+\dots+n=\dfrac{n(n+1)}{2}$$ <span class="exam-refs">— Lessons: <a href="{{ '/contents/chapter03/03_03_Mathematical_Induction/' | relative_url }}">03-03</a></span></summary>

- **Basis.** For $$n=1$$: $$1=\dfrac{1\cdot 2}{2}$$.
- **Inductive step.** Assume $$1+2+\dots+k=\dfrac{k(k+1)}{2}$$. Then
  $$1+2+\dots+k+(k+1)=\dfrac{k(k+1)}{2}+(k+1)=\dfrac{(k+1)(k+2)}{2}.$$
- By mathematical induction the identity holds for every $$n\ge 1$$ ([03-03]({{ '/contents/chapter03/03_03_Mathematical_Induction/' | relative_url }})).

</details>

<details markdown="1" id="g4">
<summary>Question 4: Dijkstra from $$V_1$$ to $$V_5$$ <span class="exam-refs">— Lessons: <a href="{{ '/contents/chapter17/17_01_Shortest_Path_and_Dijkstra/' | relative_url }}">17-01</a></span></summary>

- Edges (read from the figure): $$V_1V_2\,5$$, $$V_1V_3\,7$$, $$V_1V_4\,10$$, $$V_2V_3\,2$$, $$V_2V_5\,4$$, $$V_2V_7\,3$$, $$V_3V_4\,5$$, $$V_3V_5\,7$$, $$V_3V_6\,1$$, $$V_4V_6\,3$$, $$V_5V_6\,1$$, $$V_5V_7\,7$$, $$V_5V_8\,3$$, $$V_6V_8\,5$$.
- Tentative labels in the order vertices are settled ([17-01]({{ '/contents/chapter17/17_01_Shortest_Path_and_Dijkstra/' | relative_url }})):

| Step | Settled vertex | $$V_1$$ | $$V_2$$ | $$V_3$$ | $$V_4$$ | $$V_5$$ | $$V_6$$ | $$V_7$$ | $$V_8$$ |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | $$V_1$$ | 0 | 5 | 7 | 10 | $$\infty$$ | $$\infty$$ | $$\infty$$ | $$\infty$$ |
| 1 | $$V_2$$ | | 5 | 7 | 10 | 9 | $$\infty$$ | 8 | $$\infty$$ |
| 2 | $$V_3$$ | | | 7 | 10 | 9 | 8 | 8 | $$\infty$$ |
| 3 | $$V_6$$ | | | | 10 | 9 | 8 | 8 | 13 |
| 4 | $$V_7$$ | | | | 10 | 9 | | 8 | 13 |
| 5 | $$V_5$$ | | | | 10 | 9 | | | 13 |

- A shortest path from $$V_1$$ to $$V_5$$ has length $$9$$: $$V_1\to V_2\to V_5$$. Two other paths have the same length: $$V_1\to V_3\to V_6\to V_5$$ and $$V_1\to V_2\to V_3\to V_6\to V_5$$.

</details>

</div>
