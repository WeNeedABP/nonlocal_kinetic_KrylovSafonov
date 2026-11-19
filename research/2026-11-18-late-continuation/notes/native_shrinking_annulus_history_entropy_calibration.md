# A shrinking-annulus history has order-one coefficient entropy and tiny native work

Date: 2026-11-18 UTC. Author: `/root/native_current`.
Identifier: **NCE31**, version 1.
Status: proved short-history calibration; independent audit requested.
This is not a macroscopic native counterexample, a signed-current
counterexample, or a counterexample to the target theorem.

NSC31 already constructs genuine short-strip constant-row classical
solutions whose exact CPB selector retains full conditional contrast
at tiny folded curvature. The new point here is to scale the active
mark annulus with the strip. Its finite mark rate compensates the
shrinking duration, so a REAL finite-annulus coefficient entropy
stays of order one while the complete native work is O(alpha squared).
The exact fixed-age observer score factor still makes that annulus's
current small. A proposed raw channel-entropy telescope must retain
this distinction.

## 1. Frozen ancestry and an explicit short classical solution

The antecedents are NSC31 v1, blob
`39ae1b235c0ea72cb27f4847828fd749e0ef315d`, and CPB v2, blob
`9c264371414cff9e6206dfe9c9abb6c36147c00d`. Their full statements
and short-strip scopes were read. NCE is not a claim to have first
discovered the small-amplitude selector or its semigroup realization.

Work in d=1 and any `0<sigma<2`. Choose a fixed original constant
row `k_* in [lambda,Lambda]`, and let P_s be its additive kinetic
stable semigroup with generator `T+L_(k_*)` in the CPB convention.
Choose a bounded smooth function phi(x) in [0,1], zero on a fixed
neighborhood of x_0 and one on a disjoint fixed neighborhood of x_1,
with bounded derivatives. The two plateau radii are fixed.

For small alpha choose

    epsilon=alpha^2,
    h=alpha^m,       m>2/(1+sigma),
    ell=h^(1/sigma),
    U_alpha(x,v)=2epsilon+(1-4epsilon)phi(x)
                                      +epsilon cos(v/ell).

Then `epsilon<=U_alpha<=1-epsilon`. Define

    W_alpha(t,z)=P_(h-t) U_alpha(z),       0<=t<=h.      (NCE1)

This is an exact bounded classical solution of
`T W_alpha+L_(k_*) W_alpha=0` on the short strip; there is no forcing.
For `s=h-t`, write it explicitly as

    W_alpha(t,x,v)=2epsilon+(1-4epsilon) Phi_s(x+s v)
                +epsilon exp(-c_sigma k_* s/ell^sigma) cos(v/ell),
                                                               (NCE2)

where Phi_s is phi convolved with the integrated stable noise. The
constant `c_sigma=int (1-cos w)|w|^(-1-sigma)dw` is positive and
finite. Its precise value is irrelevant. Semigroup contraction keeps
the same global interval `[epsilon,1-epsilon]`.

The integrated-noise tail outside a fixed plateau margin is
`O(s^(1+sigma))`. This follows directly from its stable characteristic
exponent `c k_* |xi|^sigma integral_0^s u^sigma du`, or from the
usual full large/small mark split. Therefore W at `(x_0,0)` is
O(epsilon), and 1-W at `(x_1,0)` is O(epsilon), uniformly on the
short strip. Here `h^(1+sigma)=o(epsilon)` by the choice of m.

## 2. Every original native work term is small on the actual law

Uniformly over ALL sending phase points,

    A_(W_alpha)(t,z) <= C[s^sigma+epsilon/ell^sigma].     (NCE3)

Indeed the velocity second difference of `Phi_s(x+s v)` is its
spatial second difference at displacement s w. A change of variables
in the full stable mark integral, together with the uniform bounded
spatial Hessian and range of Phi_s, gives C s^sigma. The cosine
contribution is at most C epsilon ell^(-sigma). All large marks
are retained in both statements.

Consequently every actual bounded-row law on this strip satisfies

    E integral_0^h A_(W_alpha)(t,Z_t)dt
            <=C[h^(1+sigma)+epsilon]=O(epsilon),
    E integral_0^h |T W_alpha|(t,Z_t)dt=O(epsilon).       (NCE4)

The second bound follows from the exact original constant-row
equation, not from a derivative assigned to a limiting field.

Construct the exact CPB common row from this field:

    H_alpha=min(W_alpha,1-W_alpha),
    q_alpha=m_0-(Lambda/2) psi(delta_w^2 H_alpha /
                              [alpha^2(1+t)^(-2) r_0(w)]),
    m_0=(Lambda+lambda)/2,
    r_0(w)=min(|w|^2,1),       psi(a)=a/sqrt(1+a^2).     (NCE5)

At each fixed alpha this is continuous at nonzero marks, even, and
between `q_0=lambda/2` and `q_1=Lambda+lambda/2`. CPB's stable-baseline
finite-annulus construction gives a genuine common law for the two
initial points. Bounded smooth W with bounded derivatives is enough
for that construction; compact phase support is not needed here.

There are no raw overshoots outside [0,1]. Absorb CPB's selector
rounding error by the deterministic nonnegative time barrier
`int_t^h eta_alpha(s)ds`, where eta_alpha is the CPB6 slack of size
C alpha squared. Then the actual nonnegative fold F is a
supermartingale, its entrance expectation is O(epsilon), and its
full native compensator has expectation O(epsilon). Corners and
all actual receivers are included exactly as in CPB6. The original
tag value error also remains O(epsilon): its initial error and the
complete actual raw drift variation are O(epsilon), and W is already
between zero and one. In particular the scaled native work in NLA is

                alpha^(-1) O(epsilon)=O(alpha)->0.       (NCE6)

## 3. Full selector contrast persists for a real positive fraction of the short strip

Fix a small number `delta_0 in (0,1/10)`. On the actual event
`|V_t|<=delta_0 ell` and while X remains in the corresponding plateau,
consider marks in

                  A_ell={w:ell<=|w|<=2ell}.              (NCE7)

Both receivers remain on the same fold branch for small alpha.
The cosine paired increment has magnitude bounded below by
c epsilon throughout this sender/mark set. Its sign is negative
on the tag-0 plateau and positive after folding on the tag-1 plateau.
The spatial contribution is at most

                  C h^2 ell^2=o(epsilon),

using the bounded spatial Hessian. This exponent follows from
`m>2/(1+sigma)>sigma/(1+sigma)`. The time-dependent cosine amplitude
in NCE2 remains between two fixed positive multiples of epsilon.

The selector denominator on A_ell is at most C epsilon ell squared.
Therefore, uniformly on these actual central senders and times,

    q_alpha -> q_1 on the tag-0 plateau,
    q_alpha -> q_0 on the tag-1 plateau.                 (NCE8)

This is the exact smoothed CPB selector, not a discontinuous sign
row substituted at finite alpha.

Let zeta_i be the first actual velocity exit from
`|V|<delta_0 ell`, starting from `(x_i,0)`. The original stable
maximal estimate gives, for a sufficiently small fixed b>0,

    P_i(zeta_i<=b h)<=C q_1 b delta_0^(-sigma)<=1/4.    (NCE9)

Before that exit the position displacement is at most
`b h delta_0 ell`, so it remains inside the fixed plateau for
small alpha. Thus NCE8 applies on a set of actual sender probability
at least three quarters for EVERY time in `[0,b h]` on each tag.
No conditioning changes the live row; the event is used only in a
nonnegative lower-bound calculation.

## 4. A finite-annulus coefficient entropy cannot be paid by the small fold alone

For positive intensities define

    D(q||a)=q log(q/a)-q+a.

Let a(t,w)>0 be any deterministic common time/mark center, the SAME
for the two tags. State-dependent centers that read the tag through
its source position are not included. Strict convexity gives

    inf_(a>0) [D(q_0||a)+D(q_1||a)] >0.                 (NCE10)

The minimizing a is `(q_0+q_1)/2`; the strict inequality follows
because q_0 differs from q_1. Continuity and NCE8 preserve a fixed
positive lower bound for the actual central rows for small alpha.
Using NCE9 and equal original tag masses therefore proves

    sum_i (1/2) E_i integral_0^(b h) integral_(A_ell)
                    D(q_alpha(t,Z_t,w)||a(t,w)) nu(dw)dt >=c_*>0.
                                                               (NCE11)

The lower bound uses only central senders; outside them the integrand
is nonnegative. The scale identity is

               h integral_(A_ell) nu(dw)=C_sigma,

because ell^sigma=h. Every integral in NCE11 is finite for a center
bounded above and below positively. The analogous lower bound holds
for the squared row contrast relative to any deterministic common
center in the physical row interval.

There is an honest path interpretation if desired: change ONLY the
finite-rate annulus A_ell to the common center a. The finite Poisson
likelihood on this short strip is valid, with a finite bound because
`h nu(A_ell)` is fixed. Its forward relative entropy contains exactly
NCE11. No comparison of different full infinite-activity stable
coefficients is made. This is not an assertion that the raw mark
history's conditional mutual information equals this relative entropy.

Equations NCE6 and NCE11 exclude a general payment of this raw
finite-channel coefficient entropy by a constant times the complete
short-history native work divided by alpha. The countercalibration
has an actual classical equation, actual common row and actual
time occupation; it is stronger than a one-time arbitrary-prior
amplitude comparison. Its ancestry remains the NSC short-strip
mechanism.

## 5. The score factor and macroscopic history remain essential

For an FSO or fixed-period PES observer whose age stays above a
fixed positive number, the exact paired logit bound is

                    |delta_w^2 log(P_0/P_1)|<=C |w|^2

on this shrinking annulus. It holds for the actual positive tagged
populations by their relative kernel derivatives. The analogous KL
increment is at most C|w| squared. Hence the absolute contribution
of A_ell to the paired covariance current, and its physical entropy
production, over `[0,b h]` is bounded by

                C h integral_(A_ell) |w|^2 nu(dw)
                                  =C ell^2 ->0.         (NCE12)

Thus NCE11 does NOT refute a source-sensitive estimate retaining the
posterior increment or a scale-weighted coefficient energy. It
explains why removing that factor before estimating the channel
entropy would discard essential information. Balanced two-source
symmetries can further cancel a signed covariance; no negative
Shannon-current claim is made here.

Finally the strip h shrinks with alpha. This field has not been
extended to the fixed future-buffered ancient sharp investigation
with its uniform range and native bounds. The high-frequency mode
is a terminal short-strip mode; a bounded macroscopic backward
continuation is not supplied. There is no fixed coarse-to-fine
entropy gap on this shrinking construction. It therefore neither
refutes PES15/NLA11 nor resolves the repository's target. A successful
history argument may still use precisely the macroscopic evolution,
shared receiver constraints and observer scale that NCE11 omits.
