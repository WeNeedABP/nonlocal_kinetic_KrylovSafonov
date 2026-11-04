# A dimensionless relative-velocity contact across the meeting face

Date: 2026-11-04. Authors: `/root/core_challenge` and
`/root/kinetic_regularization`; the latter supplied the fixed-strip
arctangent placement and the all-dimensional fixed-direction extension.
Abbreviation: DRC. Status: fixed-strip contact theorem; the native
future-time interface remains open. This is not a target resolution.

Inputs: IWB, JCR, ATP, and ORC. ORC is frozen at
`da11ef59738a1d1a95932d14f94b1fda5f8fed20`; its independent receipt is
`challenge_audit_one_sided_relative_contact.md`, frozen
`98ced985ed6212923e4793d4a306c678fec105fa`.

## DRC1. Fixed-strip positive native sum

Fix a native strip `0<=t<=H` and its fixed future buffer. Write
`p=1+sigma` and choose IWB's integrable parameters

    max(0,sigma-d)<beta<min(1,sigma),
    max(1,sigma)<M<d+beta,       m=M-beta.

For `V=<v>` use the transport-invariant barrier

    Psi(t,x,v)=<x-tv>^M V^(-m)+V^beta.

IWB supplies, uniformly over all original even rows,

    T Psi=0,
    integral |delta_q^2 Psi| nu(dq)<=C_H Psi V^(-sigma).
                                                               (DRC1)

Choose one fixed `K_H` large enough to dominate the precise AHB range
on this strip. Let

    u_0=W+K_H alpha Psi,
    u_1=1-W+K_H alpha Psi,
    Z=u_0(t,x_0,v_0)+u_1(t,x_1,v_1),       F=-log Z.

The original receiving values are retained and
`u_i>=c_H alpha Psi>0`. The native classical index is chosen after
all fixed parameters and alpha. Its source error divided by alpha
tends to zero on each resulting contact compact.

With `L_ind` the independent pair of the TWO original marginal rows,
the literal identity is

    T_pair F = L_ind Z/Z
       -K_H alpha (L_(k0)Psi_0+L_(k1)Psi_1)/Z
       -(g_0+g_1)/Z.                                    (DRC2)

The signs of the two native sources are included in `g_i`. This
identity is legitimate because DRC1 is integrable. If the two
velocities have sizes comparable to Delta, its barrier source debit
is at most `C_H Delta^(-sigma)`. No exponential time factor has been
inserted, and no favorable-source assertion beyond DRC2 is needed.

## DRC2. One globally fixed direction and the penalty

Fix a unit vector e. For

    Y=x_0-x_1,   w=v_0-v_1,   Delta=|w|,
    a=w.e,       w_perp=w-ae,       vbar=(v_0+v_1)/2,
    D_v=(A^2+|w|^2)^(1/2),
    s=(Y.e)/D_v^p,

choose `A>>1` and a fixed exponent

    sigma/2<r<1,       C_A=(log A)^r.

The full penalty is

    P=P_rel+P_perp+P_mean+C_A arctan(s),

    P_rel=K_r log A * ((a+A)_+/A)^2,
    P_perp=K_perp log A * |w_perp|^2/(A^2+a^2),
    P_mean=K_m log A * |vbar|^2/(A^2+|w|^2).              (DRC3)

In dimension one omit `P_perp`. Every denominator is strictly
positive. The only nonsmooth second derivative is the harmless
`C^(1,1)` hinge in `P_rel`; the contact receiving estimate uses its
upper quadratic bound. In particular the spatial penalty is smooth
through `Y=0`. The direction e is fixed globally and is NOT the
radial direction `Y/|Y|`.

All three velocity penalties have zero physical transport. The exact
remaining derivative is

    T_pair P = C_A a D_v^(-p)/(1+s^2).                    (DRC4)

## DRC3. Initialization and high-contact placement

Fix a sufficiently small epsilon>0. The native fixed receiving-fiber
initialization gives, in balls of radius `delta A` about `-Ae` and
`+Ae` at the original compact spatial anchors, velocities with
corresponding deficits at most `C_delta alpha A^sigma`. This is the
literal VFC/DSC finite-ball estimate, with delta fixed first. Choose
delta sufficiently small after `K_perp,K_m,epsilon` are fixed. At
these two velocities, `P_rel=0`, while `P_perp+P_mean` is at most
`epsilon log A`. The arctangent term is `O(C_A A^(-p))` because the
anchor spatial pair is compact. Also `Psi=O(A^beta)` at time zero.
Since beta<sigma, this supplies a candidate with

    F-P >= log(1/alpha)-(sigma+epsilon)log A-C_delta,H.
                                                               (DRC5)

No lower bound on the anchor spatial separation is needed for this
particular initialization. It is enough that the two native receiving
initializations exist at a common time and compact spatial bases.

At any contact satisfying DRC5, positivity and the lower bound
`C_A arctan(s)>=-(pi/2)C_A` give, for large A,

    P_rel+P_perp+P_mean <= (sigma+2epsilon)log A,
    Psi_0+Psi_1 <= C_H A^(sigma+2epsilon).                (DRC6)

The factor `exp(O(C_A))` has been absorbed into `A^epsilon`; this is
why `r<1` is retained. Constants independent of A are absorbed by
increasing the lower threshold for A.

Choose `K_r` first large enough that DRC6 forces `a<=-A/2`.
Then choose `K_perp` large enough that `|w_perp|<=|a|/10`, and `K_m`
large enough that `|vbar|<=Delta/4`. These deductions follow directly
from DRC3, using `sqrt(A^2+a^2)<=sqrt(5)|a|` after the first step.
In particular,

    Delta>=A/2,       -a>=c Delta,
    c Delta<=|v_i|<=C Delta.                             (DRC7)

The rational mean penalty is essential: an absolute quadratic in
`vbar` would charge a constant collision rate at inward speeds much
larger than A, whereas DRC3 preserves the scale `Delta^(-sigma)`.

The second bound in DRC6 and DRC7 imply

    |x_i-tv_i| <= C_H A^((sigma+2epsilon)/M) Delta^(m/M).

Consequently

    |s| <= |Y|/D_v^p
       <= C_H A^((sigma+2epsilon)/M) Delta^(-sigma-beta/M)
                                           +H Delta^(-sigma)
       <= C_H A^(-kappa),                               (DRC8)

where epsilon was chosen so small that

    kappa=min{sigma, sigma-(sigma-beta+2epsilon)/M}>0.

This confinement is on the FIXED strip. Its constant contains the
actual H dependence and is not used uniformly for arbitrary H.

## DRC4. The actual receiving estimate

At a global velocity contact for `F-P`, each receiving value obeys
`Z(v')/Z(v)>=exp(P(v)-P(v'))`. Consider a mark q in either original
velocity coordinate. For `|q|<=c Delta`, with a sufficiently small
structural c, DRC7 keeps the receiving a, Delta and denominators
comparable to their source values, and all rational coordinate ratios
remain bounded.

On this neighborhood the velocity Hessian allowance of
`P_rel+P_perp+P_mean` is at most

    C log A /Delta^2.                                   (DRC9)

For `P_rel`, this follows from its ordinary curvature when `|a|` is
of order A; when `|a|` is larger than a fixed multiple of A it is
flat on the entire neighborhood. For the two rational penalties,
differentiate their numerator and denominator: each velocity
derivative costs a factor `Delta^(-1)`, and their coefficients are
constant multiples of log A.

At the same receivers, s changes by a bounded factor, with first and
second velocity derivatives bounded by `C|s|/Delta` and
`C|s|/Delta^2`. Since DRC8 makes `|s|<=1`, the arctangent's Hessian
allowance is

    C C_A |s|/Delta^2.                                  (DRC10)

The paired contact exponential therefore bounds its negative part
by the sum of

    1-exp[-C log A |q|^2/Delta^2]
       and C C_A |s| |q|^2/Delta^2.

The linear gradient cancels into a favorable cosh factor and is not
estimated adversely. Integrating these allowances on the local ball
costs

    C Delta^(-sigma)[(log A)^(sigma/2)+C_A |s|].           (DRC11)

On `|q|>c Delta`, positivity alone bounds the negative log integrand
by one. Its total rate is `C Delta^(-sigma)`, independently of how
large the receiving penalty becomes. Combining the original two
marginal rows, DRC1--2, and the native source limit yields

    T_pair F >= -C_H Delta^(-sigma)
                    [1+(log A)^(sigma/2)+C_A |s|]-o_n(1).
                                                               (DRC12)

This is a fresh source/contact calculation, not a transferred
occupation estimate. In particular no fixed-core law or law coupling
is needed for DRC12. Classical essential-source contacts can be
repaired by the usual finite-annulus extremal passage: the omitted
negative logarithmic receiving tail is bounded by its finite rate,
and DRC1 separately pays the barrier tail. The native classical
index is taken after the contact compact and alpha are fixed.

## DRC5. Fixed-strip conclusion

DRC4, DRC7 and DRC8 imply

    T_pair P<=-c C_A Delta^(-sigma).

Since `sigma/2<r<1`, choose A sufficiently large, AFTER H and all
structural constants, so that

    c C_A>C_H[1+(log A)^(sigma/2)+C_A C_H A^(-kappa)].
                                                               (DRC13)

The score `F-P` then has strictly positive paired transport at any
full spatial/velocity maximum with the height DRC5. Such a high
maximum cannot be a spacetime maximum at an interior time, nor at
the native initial face of the closed strip. At those times the
one-sided time derivative and the vanishing spatial derivatives
would instead give `T_pair(F-P)<=0`.

Thus on a compactified fixed strip a high global maximum is forced
to its native FUTURE face `t=H`. Spatial/velocity compactness follows
from DRC6 and the fixed-strip coercivity of Psi; it is not a separate
unpaid boundary. The penalty is defined through the spatial meeting
face and its transport sign is the same on both sides. This removes
ORC's ordered-boundary obstruction within this precise fixed-strip
scope, in every spatial dimension.

## DRC6. The remaining temporal obligation

The order in DRC13 matters: it permits `A=A(H)`. This theorem cannot
be combined with an arbitrarily long strip while retaining the same
A, the same confinement constant, or the same source debit.

ATP gives future coercivity for a bounded-below penalty, but its
normalized barrier controls `(x-tv)/(1+t)`. The unnormalized ratio
used here can then contain the term `t Delta^(-sigma)`. It need not
be small at the maximizing time. Simply choosing that time cutoff
first and then enlarging A changes the penalty and its cutoff; it
does not constitute a noncircular choice.

Forcing velocities to grow like `A(1+t)^(1/sigma)` introduces a
moving-penalty time derivative. The direct relative/mean placement
cost is of order `log A/(1+t)`, while the desired ratio transport is
only of order `C_A A^(-sigma)/(1+t)`. The displayed parameter regime
does not absorb that cost. A separate temporal construction, an
integrated source gain, or a more selective contact argument is still
needed. DRC makes no claim that every such repair is impossible.
