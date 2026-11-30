# Q3746: a compactly supported rank-one Fourier–Weyl coefficient with nonintegrable symplectic transform

Robert Fulsche and Niklas Galke, *Quantum Harmonic Analysis on Locally Compact Abelian Groups*, JFAA 31:13 (2025), [final Question 3, p. 55](https://link.springer.com/content/pdf/10.1007/s00041-024-10140-9.pdf#page=55), ask “Is such a fact also true for more general phase spaces?” Here the fact in question is that, for trace-class A, compact support of its Fourier–Weyl coefficient F_U(A) forces F_σ(F_U(A))∈L¹. The answer is no for the pinned class of continuous Heisenberg multipliers, even for a rank-one orthogonal projection. The multiplier matters, not just its commutator: this example changes a standard multiplier by a continuous even phase.

## 1. A continuous even phase with non-summable Fourier coefficients

Write z=exp(2πix) for x∈𝕋=ℝ/ℤ. Use polynomials
```
P_0=Q_0=1,
P_{j+1}=P_j+z^(2^j) Q_j,
Q_{j+1}=P_j−z^(2^j) Q_j.
```
Their coefficients on exponents 0 through 2^j−1 are all ±1 by the disjoint blocks in the recursion. On the unit circle the parallelogram identity gives |P_j|²+|Q_j|²=2^(j+1). Let
```
h_0(x)=Σ_{k≥1} 4^(−k) Re[z^(4^k)P_{2k}(z)],
h(x)=(h_0(x)−h_0(0))/16.
```
The series is uniformly convergent since its supremum norms are at most √2·2^(−k). Each block has disjoint positive frequencies [4^k,2·4^k−1] and their reflected negatives. Its total absolute Fourier mass is 1 (each coefficient in the two bands has absolute value 4^(−k)/2). The nonzero-frequency coefficients of h are therefore not absolutely summable. The function h is real, continuous, even, has h(0)=0, and satisfies |h|<1/4. Set
```
a(x)=sqrt(1−h(x)^2)+i h(x).
```
It is continuous, even, unimodular, and normalized at zero. Neither a nor its conjugate has an absolutely summable Fourier series: otherwise the imaginary part, being a linear combination of such a function and its conjugate, would have absolutely summable coefficients.

## 2. Representation and multiplier

Take Ξ=𝕋×ℤ, with normalized Haar measure on 𝕋 and counting measure on ℤ. On H=L²(𝕋) put
```
(U^0_{(x,k)}v)(t)=exp(2πikt) v(t−x),
U_{(x,k)}=a(x) U^0_{(x,k)} .
```
The cocycle of U at (x,k),(y,l) is
```
m((x,k),(y,l))=a(x)a(y)/a(x+y) · exp(−2πilx).
```
It is jointly continuous, normalized, a cocycle by multiplication of operators, and unchanged when both arguments are negated, since a is even. The phase ratio is symmetric and cancels in the commutator, giving
```
σ((x,k),(y,l))=exp[2πi(ky−lx)].
```
This pairing identifies 𝕋×ℤ topologically with its dual. Translations are strongly continuous on L²(𝕋), the modulation variable is discrete, and the scalar phase is continuous. The representation is irreducible: commuting with all translations makes an operator diagonal in the Fourier basis (the characters are distinct), and commuting also with the modulation of index one forces the diagonal entries to be constant. Scalar rephasing does not change the commutant.

Let u=1 in H and A be the projection onto ℂu. Then U_{(x,k)}u=a(x)e_k, so
```
F_U(A)(x,k)=conj(a(x)) 1_{k=0}.
```
The coefficient both certifies square integrability and incidentally gives integrability of the representation (its absolute value is 1 on a unit-measure slice). Its support is the compact set 𝕋×{0}. But the symplectic Fourier transform is
```
F_σ(F_U(A))(y,l) = ∫_𝕋 conj(a(x)) exp(−2πilx) dx,
```
which is independent of y and has L¹ norm ∑_l|Fourier[conj(a)](l)|=∞. This proves the claimed failure.

## 3. Source/priority review, 29 November 2026

The DOI-linked final version is the 58-page publisher PDF used above. The [author arXiv record](https://arxiv.org/abs/2308.02078) and bounded exact-question searches did not provide a later revision resolving Question 3. The positive result cited in Question 3 specifies ℝ^d×ℝ̂^d with the displayed canonical multiplier, so its hypotheses do not cover this example on 𝕋×ℤ with the rephased multiplier. In the immediately preceding Question 2 the authors explicitly note invariance of *integrability of the representation* under equivalence of the multiplier. That observation concerns absolute values of individual coefficients and does not transfer to L¹ integrability of their Fourier transforms. Our example does not refute any assertion restricted to canonical product multipliers or invariantly phrased for a choice of gauge. Classical Rudin–Shapiro polynomials supply the scalar example; the construction here keeps the support and the Heisenberg commutator fixed while applying that scalar example to the exact transform in the question. Searches for the exact question and rephased/coboundary counterexamples did not locate a prior answer at this scope. This is a bounded literature check, not a priority or peer-review claim.
