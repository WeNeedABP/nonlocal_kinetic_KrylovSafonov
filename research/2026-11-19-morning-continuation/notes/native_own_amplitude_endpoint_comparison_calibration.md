# Own-amplitude dissipation does not generically dominate the full endpoint

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Identifier: **OAC32**, version 1. Status: actual-prior auxiliary
countercalibration in d=1; independent audit requested. This is NOT
a native PDE history and does not refute the complete current gate.

The question is whether concentrating STC's birth weights near the
present gives a universal full-tail canonical-path inequality

    D_(b_h) E <= C (m/h) D_(M_h) E.                  (OAC1)

The answer is negative for arbitrary actual observed priors, even with
balanced color masses, a globally semiconvex log density, and fixed
compact physical prior support. The construction keeps the exact
Brier optimizer. It uses amplitude evolution only for the auxiliary
observer, not as an alleged evolution of the physical native law.

Read completely: STC32, `alternative_soft_tempered_causal_log_kernel.md`,
`b6bc8cd06a7b3428bcdbbf7f2278c0a88e8d29ce`, and its audit
`native_audit_soft_tempered_causal_log_kernel.md`,
`6effb67ad4b72e054f5b62e0d5daab10b97b2d48`; SBC32,
`alternative_soft_endpoint_brier_clock_calibration.md`,
`9452ce0c485fbc8b9e25409b83e4ab1e8c1cdd1c`, and its audit
`native_audit_soft_endpoint_brier_clock_calibration.md`,
`9965d4fb7a3da431a342f97a19398d90267442c6`.
SBC supplies the full-density tail proof and the balanced rare-atom
experiment. The additional step here is the exact amplitude telescope,
which controls the own-amplitude dissipation on that same experiment.

## 1. Fixed m and a compact interval of actual amplitudes

Fix 0<sigma<2, 0<a<min(1,sigma), m>0, and t0>0. Put

    N_m=t0 int_0^1 s^m exp[-|w|^a/s^(a/sigma)]
                         delta_((s-1)w,w) nu(dw) ds,
    nu(dw)=|w|^(-1-sigma)dw,
    B0(dw)=t0 exp(-|w|^a) delta_(0,w) nu(dw).        (OAC2)

For tau in [1,2], let p_tau be the genuine infinitely divisible
probability density with Levy measure tau N_m. The corresponding
normalized causal vertical endpoint is tau B0. These are full laws;
all small and outer observer marks are retained.

The following extension of SBC6 is uniform over tau in [1,2]:

    sup_x p_tau(x,v)<=C g(v),
    int p_tau(x,v)dx<=C h(v),
    c g(R)<=p_tau(0,R)<=C g(R),
    c<=p_tau(0,0)<=C,                               (OAC3)

where

    g(v)=(1+|v|)^(-2-sigma)exp(-|v|^a),
    h(v)=(1+|v|)^(-1-sigma)exp(-|v|^a).

Here and below constants may depend on the FIXED m,t0,sigma,a.
To verify the extension, the large-phase-jump density in SBC7 acquires
only the factor tau(1+x/v)^m. It is at most twice the m=0 density,
so the same joint-density/marginal convolution algebra, with its
unchanged exponential coefficient, applies. The small-jump Fourier
bound uses two interior slope bands on which s^m has a fixed positive
lower bound. Its constants and all exponential-tilt bounds are uniform
on the compact amplitude interval. At the origin, the small-jump
characteristic function is positive and integrable. Dominated Fourier
convergence makes its value continuous and bounded below uniformly
in tau; the derivative bounds give a common neighborhood of positivity.
For the lower tail keep exactly one true large jump with
|w-R|<=delta and -delta/R<=s-1<=0. On this set s^m is bounded below
for all sufficiently large R, and the argument of the exponential
is R^a+O(R^(a-1)). The zero-remainder/one-large-jump probabilities
are uniformly positive. This proves OAC3 by precisely the full-law
argument of SBC, including the zero-large-jump component in the upper
bound. STC's relative first and second derivative estimates can also
be chosen uniformly on this compact amplitude interval.

## 2. One balanced prior for every amplitude in that interval

Choose C_*>2 and, for each large R, set

    epsilon_R=g(R),
    mu_0,R=(1/2)delta_(0,0),
    mu_1,R=(1/2)[epsilon_R delta_(0,R)
                   +(1-epsilon_R)delta_(0,C_*R)].  (OAC4)

These priors are independent of tau, and both masses equal 1/2.
Let P_i,tau=p_tau*mu_i,R, P_tau=P_0,tau+P_1,tau, and

    u_tau=P_1,tau/P_tau,
    E_R(tau)=int P_0,tau P_1,tau/P_tau.              (OAC5)

For a symmetric phase Levy measure J define the ACTUAL Brier
dissipation

    D_J(tau)=(1/2)int J(de)int
       [P_tau(y)+P_tau(y+e)]|u_tau(y+e)-u_tau(y)|^2 dy.
                                                               (OAC6)

Exactly as in SBC, OAC3 and uniform local relative comparison give

    c epsilon_R <= E_R(tau) <= C epsilon_R,
    D_(B0)(tau) >= c R epsilon_R,   1<=tau<=2.       (OAC7)

For completeness, on a common small ball about (0,R), the rare
contribution and P_0 are comparable to epsilon_R; the far main atom
is negligible because C_*>2. The true posterior is bounded away from
both zero and one there. On a small ball about zero, P_0 is bounded
below and the posterior tends uniformly to zero. Restricting OAC6 to
that source ball and |w-R|<delta gives the endpoint lower bound. The
risk upper bound is the sum of the rare mass and the far-main overlap,
which is bounded by C int_(|v|>=C_*R/2)h(v)dv=o(epsilon_R).
The receiving-ball ambiguity gives the risk lower bound.

## 3. The exact same-prior amplitude telescope

The family p_tau is a convolution semigroup in tau, with

    partial_tau P_i,tau=L_(N_m) P_i,tau.

The Brier first variations are beta_0=u_tau^2 and
beta_1=(1-u_tau)^2. The exact single-jump concavity identity, followed
by translation invariance and symmetry, gives

    d E_R(tau)/d tau = D_(N_m)(tau) >=0,
    int_1^2 D_(N_m)(tau)d tau
                =E_R(2)-E_R(1)<=C epsilon_R.        (OAC8)

One direct justification with all marks present is to first truncate
the Levy integral in the algebraic current identity, keeping the full
smooth densities P_i,tau, and retain its nonnegative concavity defect.
On [1,2], STC's relative second
derivative bounds imply uniform L1 bounds on L_(N_m)p_tau by
int min(|e|^2,1)N_m(de)<infinity. They also give local L1 continuity
of the amplitude derivative. The bounded first variations and the
positive densities justify the L1 chain rule. Monotone convergence
of the nonnegative defect, or the resulting integrated identity,
then yields OAC8. No relative pointwise bound on L_(N_m)p_tau/p_tau
is assumed.

Choose R_n=2^(2n). From OAC8,

    Leb{tau in [1,2]: D_(N_m)(tau)>R_n^(1/2)epsilon_(R_n)}
                                            <=C R_n^(-1/2).

The right sides are summable. Hence for Lebesgue almost every ONE
fixed tau in [1,2], all sufficiently large n obey

    D_(N_m)(tau)<=R_n^(1/2)epsilon_(R_n).

Combining this with OAC7 and cancelling the common tau factor gives

    D_(tau B0)(tau) / [m D_(tau N_m)(tau)]
                         >=(c/m) R_n^(1/2) ->infinity. (OAC9)

If the denominator vanishes, the positive numerator itself violates
OAC1. Otherwise the ratio has its ordinary meaning. Thus for almost
every amplitude in this compact interval, the observer is FIXED and
a sequence of genuine balanced priors defeats every finite constant
in the all-tail inequality OAC1. The prior is allowed to vary with n;
the observer parameters, including m and its semiconvexity constants,
do not vary along that sequence. No exceptional amplitude is claimed
to satisfy or fail the inequality by this proof.

## 4. Semiconvexity and fixed compact physical support do not repair it

STC gives D2 log p_tau>=-C Id. For any positive mixture of translates,

    D2 log P_tau
       =E[D2 log p_tau(y-Z)|y]
           +Cov(grad log p_tau(y-Z)|y)>=-C Id.       (OAC10)

This applies to the actual total prior in OAC4, with one fixed constant
along the sequence selected in Section 3. The countercalibration
therefore already has the global semiconvex log prior used by a
canonical-path argument. It does not replace that prior by Lebesgue
measure or an unrelated reference law.

Fix physical b,c with b c^(-sigma)=tau t0, and take
h_n=(c R_n)^(-sigma). The exact STC scaling sends OAC4 to the
three physical support points (0,0),(0,1),(0,C_*). The risk and the
normalized own-amplitude dissipation have no density-determinant
factor. The true endpoint has the factor h_n^(-1). Consequently OAC9
is exactly the divergence of

    E_(b,h_n) / [(m/h_n) D_(M_(h_n)) E]

for those fixed physical parameters and fixed compact support. No
tail or exit point has been projected into that support; it is the
support of the input priors only, and the entire convolution remains.

## 5. A simpler quadratic diagnostic of the near-birth limit

There is also a useful second-moment check, independent of the rare
prior argument. The endpoint has finite velocity second moment
J2=t0 int w^2 exp(-|w|^a)nu(dw). Put A=m+2/sigma. The covariance
form of N_m at frequency (xi_x,xi_v) is

    J2 int_0^1 s^(A-1)[xi_v-(1-s)xi_x]^2 ds.

The three scalar integrals are

    I0=1/A, I1=1/[A(A+1)], I2=2/[A(A+1)(A+2)].

For xi_v=1 the minimum over xi_x occurs at (A+2)/2 and equals
J2/[2(A+1)]. Thus the small-frequency Fourier-symbol ratio of the
vertical endpoint to m N_m tends to

    2(A+1)/m = 2+2(1+2/sigma)/m.                    (OAC11)

In particular the near-birth rescaling does not produce coefficient
one even in the flat-prior quadratic diagnostic: its limiting factor
is two. This is only a symbol calculation, not needed for OAC9 and
not substituted for its actual-prior proof. The stronger all-tail
failure in OAC9 comes from the vertical boundary codimension: a
large mark R must use a slope window of width O(1/R) to reach a
fixed spatial tube, while the endpoint itself is exactly vertical.

## 6. Exact surviving research scope

This disproves a generic domination of the entire endpoint by the
own-amplitude term alone, even after concentrating the birth weight
near the present. It leaves three substantive possibilities open:
the full positive physical current may pay the tail deficit; native
original-field history may rule out these priors or charge their
creation; or a source-weighted canonical-path inequality may compare
the endpoint to a combination of the own-amplitude and original
receiving reserves. ODP32's actual martingale, fidelity, square-work,
and convex-capacity constraints are not imposed on OAC4. No conclusion
about that native history gate or the target theorem is drawn here.
