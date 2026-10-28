# Pure phase singularity with an autonomous velocity kernel and smooth spatial densities

Date: 2026-10-28. Author: `/root/audit_new`.
Status: direct actual-law corollary of audited HPS and SSP; independent
audit requested. This is the simplest phase-AC obstruction in this chain.
It works for every `0<sigma<2` and every strict `0<lambda<Lambda`.

## AVS1. One actual velocity process, with no kinetic focal transform

Use the smooth nonkinetic shell coefficient from SSP, now in the actual
velocity coordinate:

    k(v,w)=a+e sum_(j>=1) cos(n_j v) psi(n_j w),
    a=(lambda+Lambda)/2, e=(Lambda-lambda)/2,
    n_j=M^j, M>=3.

Here psi is even, nonzero, smooth, supported in `1<|w|<2`, and between
zero and one. SSP's finite-shell interlacing and C2-tail convergence
construct an actual real-increment velocity law V started at any fixed
smooth compact probability density g. The process is conservative,
cadlag, purely discontinuous, with zero symmetric-truncation drift and
the exact even stable bounds lambda, Lambda.

HPS, with the smooth-shell modification SSP, proves that its projected
occupation `dt Law(V_t mod 2pi)` is PURELY SINGULAR in time and velocity
on every positive interior time interval. Choose a null Borel carrier
N for this occupation on one finite horizon. Its periodic real lift
is still null and carries `dt Law(V_t)`.

Independently of the ENTIRE V law, choose X_0 with a smooth compact
probability density h, and set

    X_t=X_0+A_t,       A_t=integral_0^t V_s ds.       (AVS1.1)

Cadlag V paths are bounded on compact time intervals, so this pathwise
integral exists without any velocity moment. Enlarging the filtration
by the independent X_0 preserves all velocity characteristics. Thus
(X,V) is an actual kinetic law with the time- and position-independent
coefficient k(v,w) above and smooth compact initial product density
`h(x)g(v)`.

The coefficient is C-infinity in `(v,w)` for every `w!=0`; it is constant
in t and x. No uniform derivative bound at w=0 is asserted.

## AVS2. The whole phase occupation is singular, while space is smooth

The kinetic phase occupation is carried by

    {(t,x,v): (t,v mod 2pi) in N}.                    (AVS2.1)

This set is null in `dt dx dv`, by Fubini (exhaust x by bounded
intervals). Hence the ENTIRE phase occupation is purely singular.

Nevertheless independence in AVS1.1 gives the spatial density

    rho(t,x)=E h(x-A_t).                             (AVS2.2)

For every integer k>=0,

    partial_x^k rho(t,x)=E h^(k)(x-A_t),
    ||partial_x^k rho||_infinity<=||h^(k)||_infinity. (AVS2.3)

These derivatives are jointly continuous in (t,x), by continuity of
A and bounded convergence. In particular rho is continuous in time,
smooth in space, uniformly bounded, and has mass one at every time.
For every finite horizon T and every finite p>=1,

    integral_0^T integral rho(t,x)^p dx dt
           <=T ||h||_infinity^(p-1).                (AVS2.4)

There is no focal time, endpoint singularity in space, or deficient
spatial Lp bound in this example. The singularity is entirely in the
conditional phase information, as manifested by the velocity carrier.

## AVS3. A smooth original finite-channel receiver still has singular future occupation

Choose a nonzero nonnegative smooth even mark density J compactly
supported in a fixed annulus and satisfying

    J(w)<=lambda |w|^(-1-sigma).

It is an ORIGINAL finite jump channel: mark the actual annular jumps
with acceptance probability `J(w)/(k(V_(t-),w)|w|^(-1-sigma))` using
independent uniforms. Its predictable compensator is exactly
`J(w)dw dt`; no process law is changed. Let `q=integral J>0`.

Its receiver measure in the post-jump velocity u has the explicit
full phase density

    r(t,x,u)=E[h(x-A_t) J(u-V_(t-))].                 (AVS3.1)

At deterministic times V has no jump, so either V_t or V_(t-) gives
the same dt-density. This follows by conditioning on the V path and
integrating the independent X_0, then changing variables `u=V+w`.
The density is smooth in both x and u, with

    |partial_x^k partial_u^l r|
        <=||h^(k)||_infinity ||J^(l)||_infinity.      (AVS3.2)

It has total mass q at every time. Thus even a smooth full-phase
receiver source does not produce a nonzero phase-AC future occupation
component for this original actual law.

More explicitly, its marked jumps land outside the null carrier
AVS2.1 almost surely: the expected number landing on that carrier is
the integral of its indicator against the AC receiver measure, hence
zero. Yet the complete ordinary dt occupation, including every
post-jump time interval, is carried by AVS2.1. Restricting the future
occupation after any of the finitely many marked jumps preserves that
null carrier. Càdlàg paths do not conflict with this fact: the carrier
is only Borel and need not be closed.

## AVS4. What remains untouched

The example has only one velocity population. It provides no two
immutable tags readable from X, and its uniformly smooth spatial
density is entirely compatible with the dual-density exclusion theorem
IF such a spatial tag were also present. It therefore does not refute
the authoritative Holder target.

Its precise consequence is that full phase-AC propagation, even of a
nonzero resolvent component from a smooth original finite-channel
receiver, is false for the unrestricted stable class. Any successful
remaining argument must use spatial-label information or a genuinely
different source-sensitive property. HPS/SSP provide the substantive
singular-occupation theorem; AVS adds only an independent smooth
position variable and literal kinetic integration.
