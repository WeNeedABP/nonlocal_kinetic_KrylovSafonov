# Actual overlap at the critical flight scale with a fixed large prefactor

Date: 2026-10-27. Author: `/root/final_geometry`.
Status: complete auxiliary corollary; independent reconstruction requested.
Input: the audited free-reset Duhamel theorem FSD,
`fast_reset_free_semigroup_duhamel_20261027a.md`, frozen blob
`f707303a6a8f89f3b3022b80274f23391c1a3e6b`, and its stated FRF
reference-overlap hypotheses. This does not prove a changing-law trace.

## CPO1. Fixed-prefactor positive overlap

Let Q_q be the actual finite Gaussian-reset laws of FSD. Let U be an
independent uniform physical observation time in a fixed interval
`[t_0,T]`, where `t_0>0`. Retain the immutable initial binary tag I, and
write

    R_q(r)=E_(Q_q) Var(I | U,X_U+rG),
    Rbar_q(r)=E_free Var(I | U,Xbar_U+rG),

where G is an independent standard spatial Gaussian. The initial tagged
law satisfies FRF's reference-overlap assumptions: nontrivial fixed tag
masses, compact initial positions, and a finite positive initial velocity
moment. Therefore there are constants `c_0>0` and `q_0<infinity` such that

    Rbar_q(r)>=c_0       for q>=q_0 and every 0<=r<=1.       (CPO1.1)

For clarity, the uniformity in r can also be obtained from the established
zero-noise free overlap: adding independent Gaussian noise cannot decrease
the conditional-variance risk. The time U remains part of the observation.

The tagged L1 estimate in FSD, integrated over U, and the Lipschitz
integrand `ab/(a+b)` give a constant C such that

    |R_q(r)-Rbar_q(r)|
       <=C [q^(-sigma)+q^(-1-sigma)r^(-sigma)],
                 q>=1, 0<r<=1.                            (CPO1.2)

Choose once and for all a finite positive L satisfying

    C L^(-sigma)<=c_0/4.                                  (CPO1.3)

For all sufficiently large q, the radius

    r_q=L q^(-1-1/sigma)                                  (CPO1.4)

lies in (0,1], and `Cq^(-sigma)<=c_0/4`. Equations (CPO1.1)--(CPO1.3)
then give the ACTUAL-law bound

    R_q(L q^(-1-1/sigma))>=c_0/2.                         (CPO1.5)

This proves positive observed common mass at the critical power with
one sufficiently large fixed prefactor. It does not say that the actual
and free convolved laws converge in L1 at that radius: the comparison
error is only bounded by `C L^(-sigma)+o(1)`. The vanishing-L1 theorem
still uses `q^(1+1/sigma)r_q -> infinity`.

## CPO2. A quantitative necessary resolution for an exact spatial label

Suppose the same actual laws also have LSP's exact conserved spatial tag

    I=chi(t,X_t)       for dt times Q_q almost every (t,path),

with one fixed Borel chi. Then `R_q(0)=0` for every fixed q, and standard
continuous L2 approximation with respect to that law's finite occupation
measure gives `R_q(r)->0` as r decreases to zero with q held fixed.

For any `0<r_1<=r_2`, the observation with Gaussian variance r_2 squared
can be generated from the observation with variance r_1 squared by adding
independent Gaussian noise of variance `r_2^2-r_1^2`. The conditional
variance identity, with U still observed, therefore gives

    R_q(r_1)<=R_q(r_2).                                  (CPO2.1)

Combining monotonicity with (CPO1.5) shows that any radius with
`R_q(r)<=c_0/4` must satisfy

    r<L q^(-1-1/sigma)                                  (CPO2.2)

for all sufficiently large q. Thus an exact measurable label surviving
these genuine reset laws must be recoverable only at spatial resolutions
below this microscopic flight scale. This is a necessary condition on
the surviving label, not a claim that such a label exists.

## CPO3. Endpoint trace sufficient for the original contradiction route

In the LSP/FGR/FRTC setting, it would now suffice to prove, for one L
satisfying (CPO1.3) and some sequence `q_n->infinity`,

    R_(q_n)(L q_n^(-1-1/sigma))->0.                       (CPO3.1)

It contradicts (CPO1.5) directly. The fixed prefactor may depend on the
fixed structural constants and the reference initial law; it is not
required to work uniformly over unrelated initial laws. A trace at a
smaller unspecified prefactor does not automatically meet this criterion.

No such uniform changing-law trace is established here. The exact label
at zero noise for each q, or its reference-law trace, does not imply
(CPO3.1). The original unrestricted Holder problem remains unresolved.
