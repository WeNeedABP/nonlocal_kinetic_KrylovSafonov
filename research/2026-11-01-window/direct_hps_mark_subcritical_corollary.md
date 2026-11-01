# Direct subcritical spatial-mark calibration

Date: 2026-11-01. Author: `/root/direct_route/audit_ock`.
Status: direct corollary of CMS, with a strictly broader spatial premise.
Source: `direct_hps_calibrated_mark_spatial_gain.md`, audited base blob
`fe358dc3653ac776f9b06ab73887c88923e84485`.

Keep the CMS positive packet assumptions in any dimension, with
`0<sigma<2`, `p=1+sigma`, and `q=epsilon/a0<1`. Instead of tying spatial
writes to the velocity write, assume directly that every active write
satisfies

    |m||w|<=C_v,
    |n|<=C_x(1+|w|^(-1))^a,          0<a<p.          (MSC1)

In particular, `|n||w|^a<=C_x` is a sufficient stronger form. Spatial
writes may be nonzero even when `m=0`, and the Fourier measures may be
dense and arbitrarily Borel in time and mark.

Then the entire CMS conclusion holds: for some sufficiently small
`0<gamma<min(1,a,2-sigma)`, and

    zeta=gamma(1/a-1/p)>0,

every dominated spatial characteristic satisfies, for `R=|xi|>=1` and
`0<H<=t`,

    |f(t,xi,0)|<=C R^(-zeta)
        +3 exp[-c(1-q)a0^(1/p)H R^(sigma/p)].         (MSC2)

Here is the only change needed in CMS's proof. The velocity-weight
contraction uses only `|m||w|<=C_v`, so CMS2--4 are unchanged. For the
exit reward put `b=gamma/a<1`. Direct calibration gives

    |n|^b<=C(1+|w|^(-gamma)).

Consequently, for `eta!=0`, the same normalized accepted row obeys

    integral |n|^b B_(s,eta)(dn,dm)
      <= C epsilon/[a0 c_(d,sigma)|eta|^sigma]
          integral (1-cos(eta.w))(1+|w|^(-gamma))nu(dw)
      <= Cq(1+|eta|^gamma).                          (MSC3)

The second stable integral scales as `|eta|^(sigma+gamma)` and is finite
because `gamma<2-sigma`. At `eta=0`, the unnormalized accepted rate
vanishes. Thus MSC3 is exactly the reward bound used in CMS5. Its
contracting complete-event Green operator, inclusion of the exit write,
fractional-power displacement inequality, and final no-reset estimate
all apply without modification.

This corollary reaches the natural mark-only calibration from below the
critical exponent. It does not extend to `a=p`: the exit power vanishes
there, and the actual critical focal example refutes a general pointwise
Fourier power at that endpoint. Critical time-integrated spatial L2
occupation remains a separate problem.
