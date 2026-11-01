# Why the terminal Riesz mechanism does not yet produce occupation

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: exact chronological identities and a limited oscillatory
exclusion. This concerns STC/JFG's possible continuation, not a general
positive-time carrier theorem.

## FPT1. The focal cancellation singles out one time

For a deterministic absolutely continuous scalar g and an actual
kinetic path X'=V, integration by parts gives

    d[X_t+g(t)V_t]=(1+g'(t))V_t dt+g(t)dV_t.          (FPT1)

To remove the continuous transport drift for every incoming state,
one needs g'=-1 almost everywhere. Then g is affine and can vanish at
at most one time. The exact identity X_T=Y_T used by STC/JFG is thus
intrinsically tied to one focal terminal time.

Conversely, if g vanishes on a positive-measure set E, the elementary
zero-set property of absolutely continuous functions gives g'=0 for
almost every t in E. On E, the drift in FPT1 is V_t dt and the projected
stable clock |g(t)|^sigma dt is zero. Replacing the single focus by a
positive-time zero set does not retain the scalar elliptic reduction:
it restores precisely the unregularized physical transport there.

Countably many focal blocks still have only countably many endpoints.
If a distinguished terminal time is randomized, each realized path
still has a singleton distinguished time, of zero Lebesgue measure;
Tonelli gives zero expected occupation on those pathwise distinguished
instants. Neither operation creates a positive dt dP carrier.

## FPT2. A restricted time-modulated Riesz decoder also fails in occupation

Here is a direct actual-compensator test for a limited extension of
JFG's Fourier decoder. Work in dimension one on a compact time interval
inside (0,T). Let k_j tend to infinity and let theta_j be deterministic
absolutely continuous phases. Suppose for some C1 function c(t),

    ||theta_j'/k_j-c||_infinity ->0.                 (FPT2)

For the actual occupation rho=dt Law(X_t,V_t), set

    E_j(t,x)=exp(i[k_j x+theta_j(t)]).

Then E_j converges weak-* to zero in L-infinity(rho). In particular,
whenever the Cesaro averages N^(-1)sum_(j<=N)E_j converge pointwise on
a measurable set, their limit is zero rho-almost everywhere on that
set. A nonzero Riesz decoder of this restricted form cannot carry
positive occupation.

In fact C1 regularity of c and uniform convergence in FPT2 are not
needed: the conclusion holds whenever theta_j'/k_j converges in L1
to a finite integrable deterministic function c. It also holds when
the sequence of normalized derivatives is relatively compact in L1,
by the subsequence criterion.

Proof of the stronger version. Fix a smooth compact test F(t,x,v),
a small delta>0, and a smooth temporal approximation c_e to c in L1.
Let chi_delta(z) vanish on |z|<=delta and equal one on |z|>=2delta.
Apply the actual weak equation to

    Phi_j=F(t,x,v) E_j(t,x) chi_delta(v+c_e(t))
                                        /[i k_j(v+c_e(t))].

The transport derivative equals F E_j chi_delta plus an integrated
error bounded by

    C_delta ||theta_j'/k_j-c_e||_(L1(dt))+C_(delta,e,F)/k_j.

This follows by differentiating the phase; all derivatives of the
fixed smooth amplitude, including c_e', cost 1/k_j. The actual even
jump row acting on Phi_j also costs C_(delta,e,F)/k_j after integration.
Indeed the v-dependent amplitude and its first two derivatives are
bounded by C/k_j, its symmetric small-increment remainder is at most
C|w|^2/k_j, and its large-increment bound is C/k_j. The stable upper
row integrates both estimates for every 0<sigma<2. No coefficient
derivative or frozen row is used. Time compact support removes the
endpoints.

The velocity-projection version of inherited PTC gives, uniformly in
every deterministic center and in t on this compact interior strip,

    P(|V_t+c_e(t)|<=2delta)<=C delta^beta.

It therefore pays the removed resonance neighborhood uniformly in e.
Let j tend to infinity, then c_e tend to c in L1 at fixed delta, and
finally delta decrease to zero. This proves integral F E_j d rho->0.
Smooth-test density in L1(rho), using |E_j|=1, proves weak-* convergence
against every L1(rho) test.

Cesaro averaging preserves the weak-* limit. On a set where those
averages converge, their modulus is bounded by one, so dominated
convergence applies after multiplication by any L1 test supported on
that set. The pointwise limit must therefore be zero there.

For relatively compact normalized derivatives, every subsequence has
an L1-convergent subsubsequence and the same proof applies. Thus the
whole original sequence has the asserted weak-* limit. A positive
occupation Riesz decoder with these affine spatial phases would have
to lose that temporal compactness; a uniformly bounded BV norm of the
normalized velocities (both their L1 norms and total variations), for
example, cannot do so on a compact strip.

The same argument works in every dimension for phases
exp(i[k_j xi_j.x+theta_j(t)]), with arbitrary unit vectors xi_j. Use
the denominator xi_j.v+c_e(t), whose fixed-cutoff derivative bounds
are uniform in xi_j, and the uniform scalar-projection version of PTC.
No convergence of the directions xi_j is needed.

This is much weaker than exclusion of an arbitrary measurable
time-dependent carrier. It permits neither arbitrary normalized phase
velocities without L1 compactness nor spatially varying phase velocities
with no paid derivatives. Those are cases in which this test fails to
control the time approximation or the transport denominator.

## FPT3. Remaining chronological issue

CIS proves that lower activity and a common field alone cannot yield a
small raw-channel estimate at every terminal time. FPT1 identifies the
transport term that returns when one tries to make that mechanism
persistent. FPT2 excludes a limited temporally compact phase modulation directly
from the actual upper compensator and inherited velocity concentration.
Neither argument bounds that transport term for an arbitrary Borel
carrier or supplies the required source-time averaged information loss.
