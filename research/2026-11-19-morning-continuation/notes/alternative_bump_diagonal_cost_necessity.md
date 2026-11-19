# The small-ball diagonal cost cannot simply be canceled

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **BDC32**, version 1.
Status: exact auxiliary calibration. No native complementary-pair or
zero-birth counterexample is asserted.

BPM32, `native_velocity_bump_ratio_positive_system.md`, blob
`007a622276bde25c03554d27a083e2320602782a`, retains the complete
original curvature and receiving gaps. Its diagonal coefficient also
contains `C_psi r^(-sigma)` for a velocity bump of radius r. It is
tempting to cancel this term with the within-ball receiving gap, since
that gap indeed cancels the artificial bump curvature for a constant
original field. The following exact original solution shows that this
does not yield a uniform radius-independent diagonal inequality for
the same finite-mode projection.

## 1. A smooth nonnegative exact original solution

Fix d, sigma in (0,2), and a constant admissible isotropic row k_0>0.
With the paired convention of BPM32 put

    kappa=k_0 int_R^d [1-cos(w_1)] |w|^(-d-sigma)dw.

This is finite and strictly positive: near zero the integrand has a
quadratic bound, and at infinity it is bounded. Stable scaling and
evenness give exactly

    L_(k_0) cos(v_1/r)=-kappa r^(-sigma)cos(v_1/r).    (BDC1)

Choose epsilon=1/4 and define

    H_r(t,x,v)=1+epsilon exp(kappa t/r^sigma)cos(v_1/r),
    0<=t<=T_r=(log 2)r^sigma/kappa.                  (BDC2)

The function is smooth, independent of x, globally bounded, and
`1/2<=H_r<=3/2` on this entire strip. It satisfies the original equation

                   T H_r+L_(k_0)H_r=0               (BDC3)

with no source. All full-tail integrals in BPM32 are finite. The
short strip length is intentional: this is a local differential
calibration, not a fixed-window native solution family.

## 2. The exact ratio minimizer and its growth

Let `h_r=H_r+1` and

    psi_r(v)=(1-|v|^2/r^2)_+^4,
    m_r(t,x)=inf_(|v|<r) h_r(t,x,v)/psi_r(v).

Write `a=epsilon exp(kappa t/r^sigma)`, so `1/4<=a<=1/2`.
For y=v/r in the open unit ball,

    cos(y_1)>=1-|y|^2/2,
    (1-|y|^2)^4<=1-|y|^2.

Consequently

    2+a cos(y_1)-(2+a)(1-|y|^2)^4
                         >=(2+a/2)|y|^2.            (BDC4)

The ratio therefore has its unique minimizer at the literal original
velocity v=0. Its value and derivative are

    m_r(t,x)=2+a,
    partial_t m_r(t,x)=kappa r^(-sigma)a.            (BDC5)

In particular the value lies between 9/4 and 5/2, while its positive
time derivative is at least `(kappa/4)r^(-sigma)`. There is no spatial
derivative to hide this growth in a choice of drift.

The original source has zero tangent-plus-generator sum: the positive
time derivative is paid by the genuinely negative original curvature
of H_r at v=0. The complete original curvature and receiving-gap
quantities retained by BPM32 are nonnegative and cannot be subtracted
from the left side of a proposed improved inequality.

## 3. The guaranteed separated-mode transitions do not pay it

For completeness, add any fixed finite collection of distinct velocity
centers, using the same radius r small enough that their closed balls
are disjoint. Each corresponding ratio m_l has

                       3/2<=m_l<=5/2,              (BDC6)

where the upper bound uses the center as an admissible competitor.
The BPM13 guaranteed transition rates from the ball centered at zero
to those fixed separated centers have order r^d: their receiving bump
mass is `J_l=r^d J_0`, and the distance factor stays uniformly bounded.
The same is true after taking any fixed fraction of those rates, as in
the bump-union mode construction. Thus their conservative generator
satisfies

    sum_(l!=0) c_(0l)(m_l-m_0) >=-C r^d.             (BDC7)

Combining BDC5 and BDC7 gives

    partial_t m_0+sum_(l!=0)c_(0l)(m_l-m_0)
                    >=(kappa/4)r^(-sigma)-C r^d.    (BDC8)

A radius-independent upper bound `C_* m_0` is impossible as r tends
to zero, even before any nonnegative original reserves are added to
the left side. This also excludes a cancellation that would leave
only the original additive source A=0 and fixed separated-mode rates.

## 4. Exact scope and the useful alternative

The example does not say that every occurrence of the bump diagonal
must be estimated crudely, or that a source-sensitive native argument
cannot improve its integrated effect. In particular this example has
no zero native birth and is not a complementary normalized pair. The
two native fields and their full gap constraints may provide extra
information that is absent here.

It does show why an ACTUAL velocity-state jump generator is a genuine
change of mechanism. A velocity-only Moreau envelope with its own
full velocity process can keep the original negative-curvature payment
inside that generator while its spatial drift follows a true original
winner. The finite bump label by itself cannot represent those inner
velocity transitions: returning to the same label produces no change
of m_0. Recovering a source bound independent of r therefore requires
additional state, additional transitions with a proved source ledger,
or a specifically native estimate; it cannot follow merely by retaining
the already displayed nonnegative within-ball gap in BPM32.
