# A precise projected trace obligation for recent actual resets

Date: 2026-10-27. Author: `/root/final_geometry`.
Status: complete conditional auxiliary criterion; the uniform-integrability
premise below is NOT proved from the original stable lower bound.
This records the actual recent-reset mechanism tested at the end of the
window. It does not identify Palm velocities with ordinary occupation
velocities without paying their intervening trace.

## RPT1. Exact recent-age occupation and its weak Palm limit

Fix one conservative actual kinetic law on `[0,T]` with continuous X,
cadlag V, `X'=V`, and genuine finite Gaussian resets of rate q>0 with
receiving density gamma. Retain the original predictable jump component.
Let S_j be its reset times. Set the age A_t=t-S_j after the latest reset,
and A_t=infinity before the first reset. Define finite phase measures

    rho(dt,dx,dv)=E[delta_(X_t,V_t)(dx,dv)]dt,
    mu(dt,dx)=int rho(dt,dx,dv),
    nu_h(dt,dx,dv)=h^(-1)E[1_(A_t<h)delta_(X_t,V_t)(dx,dv)]dt.

The exclusion before the first reset prevents a spurious initial birth
term. For every h>0, `nu_h<<rho`; its base projection satisfies

    nu_h^X=f_h mu,
    f_h(t,x)=h^(-1)P(A_t<h | t,X_t=x),                       (RPT1.1)

where the conditional probability is with respect to finite occupation.
In particular `0<=f_h<=1/h` and `||nu_h||<=E N_T=qT`.

For every bounded continuous phase test F,

    int F dnu_h -> q int mu(dt,dx) int F(t,x,u)gamma(u)du.
                                                                    (RPT1.2)

Indeed on each path the left integral is the sum over its finitely many
reset times of

    h^(-1) int_0^(min(h,T-S_j,S_(j+1)-S_j))
              F(S_j+a,X_(S_j+a),V_(S_j+a))da.

Right continuity sends each summand to `F(S_j,X_(S_j),U_j)` as h->0.
Reset times equal to T have probability zero. The sum is dominated by
`||F||_infinity N_T`, which is integrable. The actual receiving-mark
compensator then gives (RPT1.2), since X is continuous at a reset. This
uses only actual right continuity and the actual reset compensator.
It does not condition the original future motion to be independent of
the reset clock, and it does not suppress the original small jumps.

## RPT2. A sufficient projected trace premise

Assume, for this ONE fixed law, that the functions f_h for sufficiently
small h are uniformly integrable in L1(mu):

    lim_(M->infinity) sup_(0<h<h_0)
                  int f_h 1_(f_h>M) dmu=0.                  (RPT2.1)

Equivalently their projections have uniform absolute continuity relative
to mu. This is an additional assertion, not a consequence of the bound
`f_h<=1/h` or the bounded total mass qT.

Under (RPT2.1), (RPT1.2) extends to every product test
`b(t,x) psi(v)` with bounded Borel b and bounded continuous psi. To see
this, approximate b in L1(mu) by uniformly bounded continuous base
functions. Uniform integrability pays their error uniformly under
`nu_h^X=f_h mu`, while the limit base measure qmu pays the same error
there. Apply (RPT1.2) to each continuous approximation and then remove
the approximation. This is precisely the passage that weak convergence
alone does not permit.

Disintegrate `rho=mu(dt,dx)pi_(t,x)(dv)`. Fix a nonzero nonnegative
continuous compactly supported velocity test psi, and set

    B_psi={(t,x): int psi(v)pi_(t,x)(dv)=0}.

Since `nu_h<<rho` and psi is nonnegative,
`int 1_(B_psi) psi dnu_h=0` for every h. The extended limit gives

    0=q mu(B_psi) int psi(u)gamma(u)du.

The Gaussian is strictly positive, so `mu(B_psi)=0`. Choose a countable
collection of such tests in all rational velocity balls. It follows
that for mu-almost every base point, pi assigns positive mass to every
nonempty open velocity ball: its support is all of R^d.

Consequently, when the original bounded-test hypotheses of PSH hold,
its conditional law cannot be supported in an affine hyperplane on a
nonzero singular projected component. PSH then yields

    mu is absolutely continuous with respect to dt dx.       (RPT2.2)

This conclusion is for the fixed law. It supplies neither a uniform
density modulus for varying laws nor overlap of the two spatial tags.

## RPT3. Why the premise is a real additional obligation

Even finite Gaussian resets and strong Frostman bounds do not by
themselves establish (RPT2.1). Take a free reset flight with no original
stable component, initial velocity zero, and an independent initial
position Z supported on a compact Lebesgue-null set with a nonatomic
Frostman law. Then, before its first reset,

    mu contains exp(-qt)dt Law(Z)(dx).

After at least one reset and at each fixed positive observation time,
the position conditional on its reset clock is Z plus a nondegenerate
Gaussian displacement. This part of the projection is absolutely
continuous. In particular every nu_h^X is absolutely continuous with
respect to Lebesgue measure, since its age indicator requires a reset.
Yet (RPT1.2) says that nu_h^X converges weakly to qmu, whose no-reset
component remains singular. Uniform integrability relative to mu would
allow the fixed singular support to be tested in that convergence and
would give a contradiction. Thus (RPT2.1) fails in this example.

If the initial Z is Frostman of every exponent eta<1, as in DFP1, the
same bound holds for every time marginal of this free-reset process:
conditional on its independent flight displacement, it is a translate
of Z. Thus even these uniform all-subunit Frostman estimates do not
repair the specific recent-age trace. This example omits the original
stable LOWER bound and is not an admissible counterexample to the target.

## RPT4. Exact remaining actual-law question

The new concrete obligation is to control the conditional young-age
densities in (RPT1.1) using the retained nondegenerate original stable
component. A sufficient estimate is (RPT2.1), or a localized version
strong enough to pass the Borel sets B_psi above. The tested approach
has not proved that estimate.

It is not enough to use the Gaussian velocity law at reset times, the
bounded mass of recent-reset occupation, unconditional velocity slabs,
or spatial Frostman bounds. The missing operation is exactly extension
of the weak Palm convergence to Borel base tests under the actual
occupation. Even after that operation were paid, the separate spatial
tag overlap or changing-law noisy trace would still need a proof.
