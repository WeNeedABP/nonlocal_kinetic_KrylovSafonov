# Independent audit of energy rigidity with phase or projected occupation bounds

Date: 2026-10-29. Reviewer: `/root`.

**CANDIDATE_VERSIONS**

- ECR, `coupling_recurrent_clock_energy_rigidity.md`,
  `96209ddf247914ec5a1e87c4bf8e4f3d44154d0a`.
- PER, `coupling_projected_density_energy_rigidity.md`,
  `ac35e14f3ae4d9e43c8f68e9fc5bde2601fea36c`.

**VERDICT: NO_GAP_FOUND**, under the additional hypotheses stated in
these two notes. Both complete files were read and the inequalities
and compactness argument below were reconstructed independently.
This is not a proof of the unrestricted target. In particular,
neither arbitrary-row adjoint tests nor the required family-uniform
spatial occupation bounds are inferred.

## 1. What full receiving energy actually controls

For a bounded departure velocity b and
omega(v)=(1+|v|)^(-1-sigma), the elementary inequality

    |v-b|^(-1-sigma) >= c_R omega(v), |b|<=R,

pays every receiving velocity, including the far tail. If m is the
average of u against the fixed compact probability psi_1, then
Jensen gives |u(b)-m|^2 <= C_R Gamma(u)(b). Combining this with the
same inequality before averaging gives

    int omega(v)|u(v)-m|^2 dv <= C_R Gamma(u)(b).

This is a pointwise source inequality. It does not require an actual
conditional velocity density, an adjoint identity, or a changed law.

ECR averages it against its phase Lebesgue lower bound. PER instead
disintegrates the bounded-departure occupation over its spatial
projection and takes the Radon--Nikodym submeasure of
r_R(t,x)dt dx. The resulting probability kernel remains supported
on |b|<=R. Thus int r_R A_n <= C_R E_n is valid even for a monokinetic
conditional departure law. No compensator is claimed under a future
or otherwise weighted probability.

## 2. Removing the weight in PER has the correct order of limits

The functions A_n restricted to a bounded receiving interval are
uniformly bounded. Since r_R increases to a strictly positive
function almost everywhere, first R can be chosen to make
Leb{r_R=0} small; next delta makes Leb{r_R<delta} small; only then is
n sent to infinity in the estimate on {r_R>=delta}. This proves
ordinary local phase L2 flattening, with no claimed quantitative rate.

For the transpose error, the common sub-sigma/2 growth envelope gives

    sup_n int_(|v|>M) omega(v)|u_n-m_n|^2 dv ->0.

Weighted Cauchy--Schwarz against the uniformly bounded
int |G_(n,j)|^2/omega pays that tail. On a fixed bounded interval
the just-proved local convergence pays the remaining integral.
A uniform vanishing weighted L2 tail is exactly the alternative
hypothesis needed for this step; merely individual tail integrability
would not suffice.

## 3. Two exact transposes yield strong compactness

The exact pairings and zero total mass of G_(n,j) remove m_n from
the nonlocal term. The two tested equations are

    (partial_t+b_j partial_x)m_n
       =-partial_t e_(0,j)-partial_x e_(1,j)-e_(2,j)+tested h_n.

All errors converge in L2. Distinct means b_1,b_2 therefore give
both first derivatives of m_n tending to zero in H^-1(D). A weak
subsequence has a constant limit on connected D.

The local strong convergence argument is valid for this negative
Sobolev norm. After multiplication by a fixed compact smooth cutoff,
weak L2 convergence on a fixed support implies strong H^-1 on R^2:
bounded Fourier frequencies use dominated convergence of the
Fourier transforms; the high-frequency integral is uniformly
O(R^-2). The same applies to the cutoff-derivative terms. Multiplying
the H^-1(D) derivative errors by the cutoff is bounded. Finally,

    ||g||_2^2=||g||_(H^-1)^2+sum_l ||partial_l g||_(H^-1)^2

proves the claimed strong local L2 convergence. No boundary condition
for m_n, unquoted coercivity lemma, or transport regularity is hidden.

## 4. Evaluation on the actual occupation is separately paid

ECR transfers ordinary convergence through uniform integrability of
the phase densities. PER needs only spatial uniform integrability:
its pointwise departure inequality already controls u_n-m_n in
L2 of the actual bounded-velocity occupation. The remaining m_n-c
depends only on (t,x), so spatial uniform integrability and the common
bound for m_n suffice. This retains actual singular velocity laws.

If both tagged masses on one fixed compact box exceed m_*, then

    int |c-I_n| dmu_n >= min(mass_0,mass_1) >= m_*.

The triangle inequality with the two vanishing deficits gives the
contradiction. For one fixed law with a positive-a.e. L1 spatial
density, its bounded-velocity projected densities increase to that
density; hence PER's lower envelopes and spatial uniform
integrability follow exactly as stated. For a varying family,
individual absolute continuity or weak convergence to a positive
density would not establish either input.

## 5. The recurrent scalar application retains the necessary tail

ECR5 was checked against the already reconstructed NSA/ASN angular
equation. Its derivative estimate is deliberately crude but sufficient:
the receiving contribution to H'=L_sigma G' is
O((2-sigma)|z|^(-1-sigma)), using integrability of G', while the source
tail uses the third derivative of G. Differentiating
phi'=-pH/z^2-gamma phi/z gives the required phi'' decay because
sigma>gamma-1. Therefore a_ang has first two derivatives bounded by
C|z|^-j on both distant tails.

Two compact velocity tests can be placed far enough from zero that
their supports remain in those tails for all bounded x!=0.
The scaling factors cancel to give uniform velocity C2 bounds for
a(x,.)psi_j. Its fractional Laplacian is bounded on compact sets and
decays by C omega on receiving tails. Centered-difference L1 bounds
pay Fubini and zero total mass. Truncation, local classical
regularity and the weighted tail then give the exact transpose.
The x=0 set is null for these Lebesgue spacetime tests; no assertion
about its coefficient values under a singular law is needed.

PCK's paid lower marginal q is positive on these distant velocity
strips, and FRA's stated scalar occupation estimate supplies the
required uniform integrability for the constructed family. This
application concerns that fixed coefficient and its original
classical fields. It does not make an unproved classical solution
out of a continuous limiting profile.

## 6. Research consequence and unpaid interfaces

Infinite collision clocks, even from an independent product
receiver, are compatible with a strong small-energy rigidity
mechanism. They do not by themselves make a sharp counterexample.

The new criterion substantially weakens phase-density demands but
still leaves two unrestricted interfaces: common positive projected
lower envelopes with spatial uniform integrability, and two exact
receiving-row transpose tests with distinct means. The arbitrary
Borel kernel hypothesis supplies neither. The original classical
realization and tested-source passage also remain mandatory.
