# Bounded logarithmic periods also have a positive degree floor

Date: 3 November 2026. Author: `/root/copy_current`.
Status: complete auxiliary candidate; independent audit requested.
This extends HPD from exact continuous homogeneity to discrete
homogeneity with a bounded dilation factor. It remains a stationary,
one-position/one-velocity result and is not the unrestricted target.

## DHP1. Statement

Use HPD's fixed parameters 0<sigma<2, 0<lambda<=Lambda, k=1+sigma,
velocity extremals, and patched viscosity convention. Fix A>1.
There is gamma_*=gamma_*(sigma,lambda,Lambda,A)>0 such that no
nonzero, sign-changing, continuous function on the punctured plane
can satisfy all of

    M^-_v U<=v partial_x U<=M^+_v U,
    U(a^k x,a v)=a^gamma U(x,v),
    1<a<=A,                 0<gamma<gamma_* .         (DHP1)

The equation is required on the whole punctured plane. A finite
bound on the fundamental annulus is automatic from continuity.
The theorem allows the discrete dilation a to vary with the candidate
and to approach one. It excludes log-periodic degree-gamma profiles
whose logarithmic periods stay bounded. No assertion is made for
periods tending to infinity.

The proof uses upper/lower half-relaxed limits. It does not need a
radial Euler derivative, an unproved modulus at v=0, or a homogeneous
tangent of a general failure family.

## DHP2. Uniform bounds and ordinary parabolic compactness

Suppose DHP1 fails and choose gamma_n->0, a_n in (1,A]. Discard
finitely many indices so gamma_n<=bar_gamma<sigma. Put

    r(x,v)=max(|x|^(1/k),|v|),
    K_A={1<=r<=A}.

Normalize max_(K_A)|U_n|=1. The signs can be seen on K_A because
integer powers of a_n send any nonzero point into
{1<=r<=a_n}. Discrete homogeneity and the fundamental-annulus bound
give, at every nonzero point,

    |U_n(x,v)|<=r(x,v)^gamma_n
                        <=max(1,r(x,v)^bar_gamma).    (DHP2)

Indeed choose an integer m so r'=a_n^m r lies in [1,a_n); then
|U_n(x,v)|=a_n^(-m gamma_n)|U_n(a_n^(km)x,a_n^m v)|
<= (r/r')^gamma_n<=r^gamma_n. Each U_n extends continuously to
the origin by value zero, solely for convenient tail representatives.

After possibly negating U_n, choose a point p_n in K_A with U_n(p_n)=1.
There is also q_n in K_A with U_n(q_n)<=0. Pass to convergent
subsequences of these points and of a_n.

HPD2's directly checked ordinary parabolic theorem applies on every
compact subset of {v!=0}: use x as time for v>0 and -x for v<0.
DHP2 pays its local and weighted-tail norms. Extract a subsequence
converging locally uniformly there to a continuous function g.
No compactness at v=0 is asserted at this stage.

Define on the punctured plane

    U^*(z)=limsup_(n->infinity,z'->z) U_n(z'),
    U_*(z)=liminf_(n->infinity,z'->z) U_n(z').

They are respectively upper and lower semicontinuous, U_*<=U^*, and

    -1<=U_*<=U^*<=1,
    U^*(p)=1 for some p in K_A,
    U_*(q)<=0 for some q in K_A,
    U^*=U_*=g                   on {v!=0}.            (DHP3)

## DHP3. Their zero-degree scaling and global extrema

If a_n->a>1, the upper and lower limits are invariant under the
dilation delta_a(x,v)=(a^k x,a v). For instance, take a sequence
z_n->z realizing U^*(z); then delta_(a_n) z_n->delta_a z and
U_n(delta_(a_n)z_n)=a_n^gamma_n U_n(z_n), with a_n^gamma_n->1.
This proves one inequality; inverse dilation proves the other.
The same argument applies to the lower limit.

If a_n->1, fix any b>0 and choose integers m_n with a_n^m_n->b.
Then (a_n^m_n)^gamma_n->1. Repeating the same sequence argument
shows invariance under delta_b for EVERY b>0.

Thus in the first case both limits are discrete degree zero; in the
second case they are continuously homogeneous of degree zero. In
either case their global supremum and infimum are attained on the
compact annulus K_A (or on {r=1} when a=1). Set

    S=max U^*=1,          m=min U_*<=0.              (DHP4)

For discrete degree zero, any nonzero point can be dilated into
{1<=r<=a} subset K_A; the semicontinuity gives attainment there.
This is where the bounded-period hypothesis is used. Maxima and
minima need not occur at the same annulus point.

## DHP4. Half-relaxed nonlocal stability

The upper limit satisfies

    v partial_x U^* - M^+_v U^*<=0,

and the lower limit satisfies

    v partial_x U_* - M^-_v U_*>=0                   (DHP5)

off the origin. Here only the respective one-sided viscosity
inequality is claimed; the two limits are not assumed equal at v=0.

To verify the first assertion, make an upper test strict in a compact
neighborhood of the nonzero contact point. Nearby contacts for U_n
converge to it. Small marks are evaluated on the smooth patch. For
every other receiving mark except a possible single mark landing at
the origin, the limsup of the receiving values is at most U^* at the
limiting receiver. The scalar integrand defining M^+ is increasing.
Reverse Fatou on truncated marks therefore bounds the limsup of the
operators by the operator of the upper limit. DHP2 supplies an
integrable common bound for the remaining tail, since bar_gamma<sigma.
The exceptional origin mark has zero Lebesgue measure. This proves
the subsolution inequality. Lower contacts, M^-, and Fatou prove the
supersolution statement. No common coefficient convergence is needed.

## DHP5. Two saturated fibers identify the same nonzero axes

At a point where U^*=S, use a constant upper test in DHP5. Every
receiving value is at most S. The positive lower row gives

    0<=M^+(patched U^*)<=0.

Consequently U^* equals S almost everywhere on that whole velocity
fiber. Upper semicontinuity upgrades this to every nonzero point of
the fiber: values S on a set of full one-dimensional measure approach
any such point, while U^* cannot exceed S.

If that fiber has x=0, it already gives g(0,1)=g(0,-1)=S. Otherwise
apply the zero-degree invariance repeatedly in the contracting
direction. The result is a sequence x_l->0 for which

    U^*(x_l,v)=S for EVERY fixed v.

For discrete invariance use x_l=a^(-kl)x0 and note that the original
constant fiber contains every velocity a^l v. For continuous
homogeneity choose any fixed contraction factor. At fixed v=+1 or
-1 the upper limit equals the continuous g, by DHP3. Sending l to
infinity again gives

    g(0,1)=g(0,-1)=S.                                (DHP6)

Repeat the argument at a global minimum of U_* using the lower
constant test and M^-. Lower semicontinuity upgrades its saturated
fiber as above, and its contracting copies give

    g(0,1)=g(0,-1)=m.                                (DHP7)

Thus S=m. This contradicts S=1 and m<=0 in DHP4. The contradiction
proves DHP1 for every stable order.

## DHP6. Direct formulation, inherited stationary results, and remaining scope

The argument also gives a shorter half-relaxed proof of HPD's exact
homogeneous degree floor. HPD's independently audited centered
oscillation lemma remains useful in its own right; it is not needed
for DHP. The common nonzero-axis limit supplied by the ordinary
parabolic estimate is what rules out a gap between upper and lower
limits on the characteristic line v=0.

The direct source for that parabolic interface remains
[Chang-Lara--Davila, arXiv:1109.3247v2, Theorem 5.1](https://arxiv.org/pdf/1109.3247),
as fully checked in HPD2 and its independent receipts. The inherited
MKF/EEX profile results and angular-kernel compactness audit have the
same provenance and limitations listed in HPD7.

The complete inherited stationary estimates are stronger in their own
class and were read in full before freezing this note:
`../../stationary_holder.md`, ST1--6, blob
`6284deb73f74ef832b40ac7e9d3773ce692776c7`, proves structural local
Holder continuity for bounded scalar stationary CLASSICAL extremal
solutions, without any homogeneity assumption; and
`../2026-10-28-window/planar_stationary_holder_all_velocity_dimensions.md`,
PSH1--7, blob `ca515cb48068f2035f7e33d02cae35c98bcd2384`, already covers
one active stationary position coordinate in every velocity dimension.
They use fixed-set coarea and literal cutoff processes at grazing
velocity, then the same ordinary parabolic interface away from it.
Thus DHP is not a new general stationary Holder theorem or the first
exclusion of classical stationary counterexample families. Its proved
content is the precise punctured-plane, continuous patched-viscosity,
sub-stable-growth, bounded-discrete-period formulation and the
half-relaxed proof. No unproved classical-to-viscosity approximation
or origin-removability theorem is invoked to compare those scopes.

An unbounded sequence of logarithmic periods does not yield a fixed
compact fundamental annulus. Opposite signs and extrema can escape
relative to one another, and the zero-degree invariance used to send
both saturated fibers to the SAME axes is then unavailable. Likewise
an ancient time-dependent kinetic profile cannot be treated by taking
x as ordinary parabolic time: its additional physical-time derivative
is not a bounded source provided by the hypotheses. Neither extension
is silently inferred from this theorem.
