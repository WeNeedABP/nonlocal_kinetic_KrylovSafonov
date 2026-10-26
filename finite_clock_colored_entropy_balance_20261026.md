# Complete finite-clock colored posterior balance with an independent copy clock

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary identity in the explicitly stated finite-clock,
whole-space setting, self-checked; independent audit pending.

Every entrance seam, physical drift, copied-clock term and interpolation
current is retained. The initial Gaussian insertion cancels the copied
clock generator. The first-order disclosure mismatch is exactly AVI's
energy-paid correction. The coefficient/color covariance Hessian term
SURVIVES as a separate residual. No cancellation of that term is claimed.

Complete inputs read: GSC frozen `c899cd0764ae0305ac26064ef22319db8f578479`,
SIC frozen `957a5aada3964f428f389fce9cee75af0ec5a645`, AVI frozen
`700c1ccc00840737c4e2656852ab6e8de2bd6772`, and their stated TTC/TCG inputs.

## FCE1. Finite actual clock, original color, and conditioning

Fix 0<epsilon<Q<infinity and A=[epsilon,Q]. The actual common clock
has Poisson intensity dr nu(dq) on A, where nu(dq)=c_alpha q^(-1-alpha)dq.
At an arrival q, a state z=(y,v) jumps to

    z'=(y,v+T_(r,z,q)(B_q)),

with a fresh standard Brownian mark and an odd map satisfying
0<l<=partial_b T<=L. Between arrivals y'=v. This is an actual finite-rate
process with generator v partial_y+L_A. The initial phase law has finite
second moment. The finite clock range and the uniform map bound then
give finite phase second moments on bounded physical intervals. The
maps may be measurable in state. No convergence of re-solved finite-
cutoff laws is asserted.

The coordinate y=-X converts the repository's backward motion X'=-V
to this convention. The original observable becomes
F(r,y,v)=f(t_star-r,-y,v). Assume here that 0<=F<=1 is sufficiently
classical on the WHOLE phase space and satisfies

    partial_r F+v partial_y F+L_A F=-h.             (FCE1.1)

All source and energy integrals used below are assumed finite. This is
an auxiliary identity; extending it to the local target requires its
stopping/exit terms, discussed in FCE8.

At physical age r let P_r be the state distribution conditional on the
ACTUAL clock history revealed up to r, with Brownian marks averaged out.
At a jump use its pre-clock prior P=P_(r-), and let F=F(r,.) on that
prior. Thus Q_r=F(r,.)P_r at physical endpoints. Future actual clock
arrivals are NOT revealed in advance. Conditional on the revealed clock
history, a future q arrival still has intensity nu(dq)dr.

## FCE2. Independent copied future covariance and log amplitude

Let B_-=[[0,-1],[0,0]], E_v=e_v e_v^T. Independently of ALL actual clocks
and Brownian marks, construct the covariance-valued process

    dC_h=(B_- C_h+C_h B_-^T)dh+E_v dS_h,   C_0=0, (FCE2.1)

where S is a full alpha-stable subordinator with measure nu. Its single-h
law equals TCG's integral_0^h(-u,1)(-u,1)^T dS_u, by time reversal of
the independent clock increments. In particular C_h is positive definite
almost surely for h>0 and has the FPV/AVI Schur-complement estimates.
We use its covariance-process generator, not the false assertion that
the two displayed h-indexed constructions have identical joint laws.

Fix 0<a_0<a_1<l^2/2 and average da/a on this interval; let W=log(a_1/a_0).
For a fixed prior P and color b write

    R(P,b;D)=integral [G_D*(bP)]^2/[G_D*P],

where G_D has covariance 2D. Its centered form differs by the fixed
square of the mean label. Define

    Rbar(r,h)=E_actual_clock E_copy integral_(a_0)^(a_1)
                             R(P_r,F(r,.);a C_h) da/a.       (FCE2.2)

At fixed r all copied-clock randomness is independent of P_r and F.
It may be included among the initial random variables when compensating
actual clock arrivals, without changing their intensity.

## FCE3. Physical drift and copied covariance drift cancel in r-h

For a fixed covariance C and amplitude a, write p=G_(aC)*P,
q=G_(aC)*(FP), m=q/p. The physical transport y'=v has, after convolution,
the usual output transport plus the constant second-order commutator
with matrix

    D_tr=-a(B_+ C+C B_+^T),   B_+=[[0,1],[0,0]].

The ordinary output transport integrates to zero in R. The commutator
contributes -2 integral p grad(m)^T D_tr grad(m). On the other hand,
B_-=-B_+, so differentiating Gaussian covariance along FCE2.1's drift
gives exactly the SAME entropy derivative. They cancel in partial_r-
partial_h. This also follows by pulling the Gaussian covariance back
through the deterministic free-flow map.

The remaining physical color drift from FCE1.1 is

    -2 <K_(aC)F,L_A F+h>_P,                        (FCE3.1)

where K is AVI4's posterior-predictor operator. The copied covariance
jump generator contributes to partial_h R the term

    integral nu(dq) [R(P,F;a(C+qE_v))-R(P,F;aC)].   (FCE3.2)

Thus subtracting partial_h adds its nonnegative variance loss.

## FCE4. An exact three-step decomposition of each actual clock jump

For q in A put m_q=E_q F(z'), J_q=m_q-F. At a fixed pre-prior P and
copied C, decompose the actual endpoint entropy change in this order:

1. Insert covariance a q E_v at the UNCHANGED start color F.
2. Change the start color F to m_q at that enlarged covariance.
3. Run the actual heat interpolation, reducing residual covariance from
   a q E_v to zero while the state and martingale color evolve.

The first step is minus

    D_q=R(P,F;aC)-R(P,F;a(C+qE_v))>=0.             (FCE4.1)

The second step is exactly

    2<J_q,K_(a(C+qE_v))F>_P
                  +<J_q,K_(a(C+qE_v))J_q>_P.     (FCE4.2)

For the third step, for 0<s<q let

    Z_s=(y,v+P_(q-s)T_(r,z,q)(B_s)),
    zeta_s=E_q[F(z')|z,B_s],
    D_s=a[(q-s)E_v+C].

Take the hidden pre-state with law P. Let p_s,q_s be the Gaussian-smoothed
state and colored densities, m_s=q_s/p_s, and set

    kappa_s=(partial_b P_(q-s)T(B_s))^2/2,
    F_s^coef=p_s E[kappa_s-a|observation],
    K_s=p_s Cov(kappa_s,zeta_s|observation),
    J_s=p_s E[partial_b P_(q-s)T(B_s) b_s|observation],
    d zeta_s=b_s dB_s.

SIC gives the exact third-step contribution

    I_q=integral_0^q ds {
       -2 integral F_s^coef |partial_v m_s|^2
       +2 integral K_s partial_vv m_s
       +2 integral J_s partial_v m_s }.           (FCE4.3)

At s=0 the state is the pre-state, color is m_q, and covariance is
a(C+qE_v); at s=q they are the actual post-state, F(z'), and aC. Thus
FCE4.1--3 sum to the actual endpoint entropy difference with no missing
endpoint term.

## FCE5. The complete balance and every residual

Since L_A F=integral_A J_q nu(dq), the common-covariance part of FCE4.2
cancels the L_A F term in FCE3.1 after actual-clock compensation. Also
FCE4.1 cancels the part of the copied-clock loss FCE3.2 with q in A.
The exact resulting identity is

    (partial_r-partial_h) Rbar
       = Ibar + Ebar_disc + Qbar_disc + Cbar_cut - Sbar_h. (FCE5.1)

Each symbol is defined as follows, with expectations and da/a averaging
as in FCE2.2:

    Ibar       = E integral da/a integral_A nu(dq) I_q;

    Ebar_disc  = 2 E integral da/a integral_A nu(dq)
                   <J_q,[K_(a(C_h+qE_v))-K_(aC_h)]F>_P;

    Qbar_disc  = E integral da/a integral_A nu(dq)
                   <J_q,K_(a(C_h+qE_v))J_q>_P >=0;

    Cbar_cut   = E integral da/a integral_(A^c) nu(dq)
                   [R(P,F;aC_h)-R(P,F;a(C_h+qE_v))] >=0;

    Sbar_h     = 2 E integral da/a <K_(aC_h)F,h>_P.

The same nu normalizes the actual and copied clock. The source symbol
Sbar_h uses h for the PDE source as in FCE1.1; the covariance horizon
is the second argument of Rbar. They are distinct quantities.

For complete clarity, Ibar still contains THREE terms: negative
diffusion, the coefficient/color covariance Hessian pairing, and the
martingale-color current. The covariance Hessian pairing has NOT been
canceled by the disclosure correction.

## FCE6. What the existing positive lemmas actually pay

Let E=E integral_0^T Gamma_(K_A)(F)(r,Z_r)dr, and integrate over a
rectangle 0<r<T, 0<h<H. GSC and AVI give

    integral |Ebar_disc| drdh <=C sqrt(H T E),
    integral Qbar_disc drdh <=W H E,
    integral |Sbar_h| drdh
                      <=2 W H Expected[integral_0^T |h(r,Z_r)|dr].
                                                           (FCE6.1)

The first inequality is understood with the absolute value bounded
after the actual pre-prior/copy/amplitude expectation; the stronger
integral of absolute pre-prior pairings follows from the same
Cauchy--Schwarz proof. SIC absorbs the martingale-color current into
half the negative diffusion term, with additional cost C H E.

AVI also bounds integral Cbar_cut drdh by C T for bounded colors.
For ONE fixed prior its omitted q charge tends to zero as epsilon tends
to zero and Q tends to infinity, by dominated convergence in AVI1.
This does not prove uniform vanishing for a sequence of different
cutoff-dependent actual priors. No such limit is claimed in FCE5.1.

Thus the unpaid interior expression is exactly

    Hbar=2 E integral da/a integral_A nu(dq)
                     integral_0^q ds integral K_s partial_vv m_s,

together with the explicitly stated cutoff charge if the copy clock
is full while the actual clock is truncated. A legitimate estimate of
Hbar that preserves its current prior is still required.

## FCE7. The integrated entropy boundary terms

On a rectangle [0,T] times [h_0,H], with h_0>0, the left side of FCE5.1
integrates to exactly

    integral_(h_0)^H [Rbar(T,h)-Rbar(0,h)]dh
       -integral_0^T [Rbar(r,H)-Rbar(r,h_0)]dr.     (FCE7.1)

This specifies all four entropy edges. AVI6-type integrated estimates
can be applied on this rectangle and then h_0 decreased when the
corresponding limits are justified. An estimate integrated over h must
not be substituted without argument for a single diagonal h=H-r.

## FCE8. Exact scope before a full-class application

The finite-clock whole-space assumptions make every actual jump
compensator and every endpoint decomposition concrete. One can justify
the smooth Gaussian pairings first with compact state localization and
h>=h_0>0. Here is an integrability check for the potentially indefinite
transport term. Gaussian posterior differentiation expresses grad(m)
as (2aC)^(-1) Cov(F,Z|observation). Contracting with
a(B C+C B^T) cancels one inverse covariance. Its integrated absolute
value is bounded by C ||C^(-1)|| times the prior phase second moment.
The latter is finite, and C_h has all inverse moments on h>=h_0 by
the same two-interval argument used in FPV. Bounded colors also give
integrated first- and second-derivative Gaussian posterior bounds of
orders (rho+A_h)^(-1/2) and (rho+A_h)^(-1), respectively. On the finite
q range their s integrals are bounded by a constant times
log(1+q/A_h). These bounds and the stated source integrability permit
removing analytic cutoffs on such rectangles. This is not a construction
of the original full measurable process by re-solving cutoff dynamics.

For the local target, one must add the entropy increments caused by
the ACTUAL stopping/exit record, including its triggering jump and
exterior color value. They are not contained in Ebar_disc and are not
automatically paid by Gamma. SCC4 shows the analogous nonnegative
information source for a label-revealing cemetery convention. Nor does
FCE5 supply a uniform bound on Hbar or the cutoff-dependent priors.

The concrete achievement is the exact cancellation of physical PDE
drift, copied-clock insertions and first-order disclosure seams, with
the remaining disclosure/current costs quantitatively paid. The
current coefficient/color Hessian term survives, and the relation of
this phase-space entropy to OCS's spatial color-loss lower bound still
requires an additional argument. The target remains unresolved.
