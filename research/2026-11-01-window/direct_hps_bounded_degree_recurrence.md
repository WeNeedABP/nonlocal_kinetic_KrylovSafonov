# Uniform highest-mode recurrence for bounded-degree lower words

Date: 2026-11-01. Author: `/root/direct_route/audit_ock`.
Status: proved refinement of the superlacunary HGR recurrence.
It gives uniform character estimates with explicit block error costs.
It is not a total-variation, entropy, or arbitrary-decoder statement.

Use exactly the superlacunary coefficient and occupation measure rho
from HGR3, with q=epsilon/a0<1 and its unique angle coefficients r_l.
All statements concern this regime, not HGR5's fixed-ratio arithmetic
frequencies.

## BDR1. A largest mode is asymptotically independent of every bounded-degree lower word

Fix an integer degree bound L>=1 and F in L1(rho). For each J, allow
arbitrary integers a_i with |a_i|<=L, 1<=i<J. Define

    P_(J,a)=sum_(i<J)a_i phi_i,
    eta_J(F,L)=sup_(a,|l|<=L)
       |integral F exp(iP_(J,a))
                       [exp(il phi_J)-r_l]d rho|.

Then

    eta_J(F,L)->0.                                    (BDR1)

The number of lower modes is unrestricted and can grow with J.
The individual character degree bound L remains fixed.

## BDR2. Uniform combined-frequency control

The HGR separation hypotheses imply

    u_J=sum_(i<J)m_i/m_J ->0,
    v_J=sum_(i<=J)|k_i|/m_J^sigma ->0.                (BDR2)

For the first assertion, m_(J-1)/m_J->0, and eventually every successive
ratio exceeds two; hence sum_(i<J)m_i<=C+2m_(J-1). For the second,
sup_i |k_i|/m_i^sigma is finite. Its lower-index sum is paid by the
first HGR separation expression, while |k_J|/m_J^sigma->0 directly.

For a fixed R>=L and 0<|l|<=R, the combined character has velocity
and spatial frequencies

    M=l m_J+sum_(i<J)a_i m_i,
    K=l k_J+sum_(i<J)a_i k_i.

Uniformly over every allowed lower word,

    |M/m_J-l|<=L u_J,
    |K|/m_J^sigma<=(R+L)v_J.

For large J the first error is below 1/2, so |M| is comparable to
m_J, with constants allowed to depend on R. Test the actual equation
with m_J^(-sigma)F exp(iP_(J,a)+il phi_J), initially for smooth compact
F. It is essential to differentiate the one combined character: its
derivatives involve only M and K, not a sum of unrelated commutators.

The fixed-amplitude product error is lower order uniformly over the
lower word. The shell J coefficient Q(M/m_J) tends uniformly to Q(l),
and the baseline symbol |M/m_J|^sigma tends to |l|^sigma. Lower and
upper shell errors are bounded exactly as in HGR by

    A_J=m_J^(-sigma)sum_(i<J)m_i^sigma,
    B_J=m_J^(2-sigma)sum_(i>J)m_i^(sigma-2),

with an R-dependent factor for the upper error. Thus if

    I_l=integral F exp(iP_(J,a)+il phi_J)d rho,
    a_l=epsilon Q(l)/(2a0 c_sigma |l|^sigma),

then uniformly in the lower word and 0<|l|<=R,

    I_l=a_l(I_(l-1)+I_(l+1))+e_l,
    |e_l|<=e_J(F,L,R)->0.                            (BDR3)

This is a finite-range approximate recurrence, not an assumption
about independence of the lower phases.

## BDR3. Finite recurrence truncation controls its unresolved high degree

Set D_l=I_l-r_l I_0. Then D_0=0, |D_l|<=2||F||_1, and D satisfies
BDR3 with the same errors. The nearest-neighbor positive recurrence
has row mass at most q. Its total accumulated forcing is bounded by
e_J/(1-q). Starting at |l|<=L, reaching a boundary at |l|=R+1 before
zero needs at least R+1-L accepted recurrence steps, of total weight
at most q^(R+1-L). Consequently

    eta_J(F,L)
       <=e_J(F,L,R)/(1-q)
                    +2||F||_1 q^(R+1-L).             (BDR4)

First choose a fixed large R and then let J grow. Sending R to infinity
proves BDR1 for smooth F. Approximation by smooth compact tests extends
it to every L1(rho) F: replacing F costs at most twice its L1 error,
uniformly in every lower word and its length.

## BDR4. Exact block accounting and what a growing block requires

For any finite set E of indices, all coefficients |a_i|<=L, and a
fixed F, recursively remove the largest index using BDR1's definition.
Since |r_l|<=1, this gives the concrete telescoping bound

    |integral F exp(i sum_(i in E)a_i phi_i)d rho
                      -(integral F d rho)product_(i in E)r_(a_i)|
                            <=sum_(i in E)eta_i(F,L).         (BDR5)

Under the qualitative HGR hypotheses alone, the right side tends to
zero for every fixed block size. It also does so for explicitly slow
growing sizes K_J for which

    K_J sup_(i>=J)eta_i(F,L)->0.

Such K_J tending to infinity can be chosen for each fixed F,L, or
diagonally for a prescribed countable collection. This is a precisely
quantified growing-block character statement. It does not assert
convergence for arbitrary growth rates.

For a block trigonometric polynomial, the right side must additionally
be multiplied by the sum of the absolute values of its Fourier
coefficients. That sum may grow exponentially with dimension. A
growing degree also changes the recurrence truncation and error
constants. Therefore BDR5 alone does not prove growing-block total
variation, entropy convergence, or relative accuracy for a decoder
whose bias tends to zero.

## BDR5. A concrete separation condition that pays all finite tail blocks

For completeness, there are admissible quantitative choices under
which the error sum in BDR5 is uniformly paid. Define

    d_J=A_J+B_J+u_J+v_J
          +m_J^(-sigma)[1+B_sigma(m_J)],

where B_sigma is the HPS fixed-amplitude commutator scale. The direct
estimates in BDR2, using the bounded derivative of Q, give for smooth
compact F and R>=L

    e_J(F,L,R)
       <=C_(F,L)(1+R)^2(1+log(1+R))d_J              (BDR6)

once L u_J<=1/2. This coarse polynomial bound covers all 0<sigma<2:
the upper-shell error is quadratic in R, the transport is linear,
and the baseline-symbol and commutator growth are no larger.

If

    sum_J J^2(1+log J)d_J<infinity,                  (BDR7)

choose R=J+L in BDR4. Then sum_J eta_J(F,L)<infinity for every smooth
compact F and fixed L. Formula BDR5 now gives a vanishing error
uniformly over ALL finite blocks E contained in {J,J+1,...}, however
large their cardinality, as J tends to infinity. The bounded-character
approximation argument extends this tail-block conclusion to every
fixed L1(rho) F without requiring summability of its own approximation
errors.

An explicit example is m_J=ceil(exp(J!)), after a finite disjoint-shell
adjustment, and k_J=floor(m_J^a) with 0<a<sigma. All terms of d_J
then decay sufficiently fast for BDR7. In the regime sigma>1 one may
choose 1<a<sigma, so m_J<k_J eventually as in the proposed coding
direction. The row and its actual-law construction remain those of HGR.

Even this stronger uniform character conclusion is not a total-variation
claim about arbitrary tests on the whole tail. The Fourier coefficient
norm and growing-degree obligations remain. The deterministic full-
dimension fiber construction in `direct_hps_vertical_fiber_size.md`
also shows why phase prescription and fixed-degree empirical tests do
not themselves provide a unique velocity decoder.
