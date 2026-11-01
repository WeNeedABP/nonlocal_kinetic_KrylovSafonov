# Grouped HPS modes: exact beat suppression and a valid high-phase limit

Date: 2026-11-01. Author: `/root/direct_route`.
Status: proved diagnostics and a superlacunary high-phase recurrence.
No unique velocity decoder, occupation graph, or target counterexample
is claimed.

Sources read in full: HPS,
`../2026-10-28-continuation/row_shell_resonance_pure_phase_singularity.md`,
blob `8f244906d70a0c2a365decf155a6e44f2c2261c4`; TIP,
`../2026-10-28-continuation/row_time_independent_pure_phase_singularity.md`,
blob `b7abc78b0803bb0f6ae612749905890055a0ba1b`; and the current
`root_temporal_resolvent_fourier_averaging.md` (RTA).

## HGR1. A Gram constraint on repeated-velocity-frequency averaging

RTA gives, for a fixed smooth compact phase-time amplitude F and arbitrary
deterministic temporal phases, a structural exponent delta>0 with

    ||E[F(t,X_t,V_t)e^(iK X_t)]||_(L2_t)<=C_F |K|^(-delta).

Let theta_j(t) be arbitrary measurable real phases and let k_1,...,k_J
be distinct spatial frequencies. On a fixed buffered time strip,
put S_J(t,x)=J^(-1)sum_j exp(i k_j x+i theta_j(t)). Expanding its square
and using RTA with a temporal cutoff gives

    integral E|S_J(t,X_t)|^2dt
       <=C/J+(C/J^2)sum_(i!=j)|k_i-k_j|^(-delta).      (HGR1)

The same estimate holds after inserting any fixed nonnegative smooth
compact phase-time amplitude, with its corresponding constant. In
particular, if J tends to infinity and the minimum separation of
the spatial frequencies tends to infinity, this average tends to
zero in occupation L2. This conclusion is independent of a growing
common velocity frequency m.

Thus an average of widely separated spatial modes cannot converge
in occupation L2 to a fixed nonzero-amplitude multiple of
exp(-i m V), even if m changes with the averaging block. A decoder
that divides by a vanishing amplitude needs a separate relative-error
estimate; HGR1 by itself does not settle such a decoder.

The HPS row budget presents an additional restriction. Repeating a
velocity frequency m on J disjoint pieces of its resonant mark range
|w| approximately 1/m splits a finite normalized activity budget:

    sum_j m^(-sigma) integral_(piece j)
                          (1-cos(mw))nu(dw)<=c_sigma.

With a fixed per-mark contrast, J equal-size pieces therefore have
individual resonant forcing O(1/J), not a fixed positive bias. Putting
all J modes on one mark band under a total Fourier variation budget
has the same total-mass restriction. A law-of-large-numbers argument
must pay this bias loss as well as the Gram constraint.

## HGR2. Two nearby velocity modes do not have independent shell phases

Here is an exact stationary diagnostic with x frozen as a parameter.
It isolates the collision recurrence before adding kinetic transport.
Take integer m>=3 and m_1=m, m_2=m+1. Choose two smooth even profiles
0<=psi_i<=1, each with positive integral,
whose physical bands, after scaling by m_1 and m_2, are disjoint and
both lie in |w| approximately 1/m. Let

    k_x(v,w)=a0-epsilon sum_(i=1)^2
                     cos(alpha_i+m_i v) psi_i(m_i w),
    q=epsilon/a0<1.

The disjointness gives the same stable interval [a0-epsilon,a0+epsilon].
Write

    Q_i(l)=integral (1-cos(lw))psi_i(m_i w)nu(dw).

For any stationary circle probability, its Fourier coefficients r_l
satisfy the exact equation

    a0 c_sigma |l|^sigma r_l
       =(epsilon/2)sum_i Q_i(l)
                [e^(i alpha_i)r_(l+m_i)+e^(-i alpha_i)r_(l-m_i)]. (HGR2)

For every nonzero l, |r_l|<=q follows directly from |r_j|<=1 and
sum_i Q_i(l)<=c_sigma|l|^sigma. For l=1, all neighboring indices
1+/-m_i are nonzero, so one gains another factor q. Moreover

    Q_i(1)<=C m^(sigma-2),

by the small-angle bound 1-cos w<=w^2/2 on the physical shell.
Consequently the full, nonperturbative stationary beat bound is

    |r_1|<=C q^2 m^(sigma-2) ->0.                    (HGR3)

This is not merely a first-order expansion. At alpha_1=alpha_2=0,
the unique bounded recurrence solution is nonnegative, by monotone
iteration with boundary r_0=1. It also has

    r_m>=epsilon Q_1(m)/(2a0 c_sigma m^sigma)>=c q,
    r_(m+1)>=c q,

because the two resonant profiles are nonzero. Thus both high phases
can have fixed positive bias while their low-velocity difference
has vanishing bias. Treating them as independent Riesz digits would
predict a constant-order q^2 difference moment and is incorrect.

Only the recurrence implication for a stationary probability is
needed here. Existence can be supplied by the elementary finite-band
Feller construction on the compact circle and time averaging; the
recurrence's sup-norm contraction at nonzero indices gives uniqueness
of its bounded solution. This frozen-x diagnostic is not asserted
to be the actual kinetic invariant law.

In the kinetic equation, a mixed phase with spatial frequency
K=k_2-k_1 and velocity frequency one additionally has transport
iK v. Its collision forcing from these small mark bands is still
O(epsilon m^(sigma-2)), whereas the transport is not lower order
relative to its own fixed velocity frequency. RTA with a fixed
velocity amplitude makes a persistent nonzero low-velocity/high-K
beat impossible. The comparisons k_i=o(m_i^sigma) for the two
individual modes do not apply to their difference.

## HGR3. A valid superlacunary phase recurrence

There is nevertheless a genuine high-phase result. Choose positive
integer velocity frequencies m_j increasing so rapidly that

    m_j^(-sigma)sum_(i<j)m_i^sigma ->0,
    m_j^(2-sigma)sum_(i>j)m_i^(sigma-2) ->0.           (HGR4)

For example sufficiently supergeometric growth works. Choose spatial
frequencies k_j with k_j=o(m_j^sigma). When sigma>1 they may also
satisfy m_j<k_j. Let psi be a fixed smooth even nonzero profile supported
in 1<|w|<2, with 0<=psi<=1, and use disjoint shells to define

    k(x,v,w)=a0-epsilon sum_j cos(phi_j(x,v))psi(m_j w),
    phi_j(x,v)=k_j x+m_j v.                          (HGR5)

This is one time-independent increment-even coefficient with the
same fixed stable bounds. Finite-shell interlacing and the uniform
C2 generator-tail bound sum_j m_j^(sigma-2)<infinity construct an
actual kinetic law exactly as in TIP. Spatial frequencies do not
enter this velocity C2 tail estimate.

Let rho be its occupation measure on a fixed compact positive-time
strip. For every fixed integer l!=0 and every fixed smooth compact
phase-time test F, test the actual equation with
m_j^(-sigma)F exp(i l phi_j). The normalized transport error is
O_F(|k_j|/m_j^sigma), hence tends to zero. The velocity product
commutator is lower order by HPS3. Lower shells contribute at most
C_l m_j^(-sigma)sum_(i<j)m_i^sigma; upper shells contribute at most
C_l m_j^(2-sigma)sum_(i>j)m_i^(sigma-2). HGR4 therefore leaves only
the same-index shell:

    integral F [a0 c_sigma |l|^sigma e^(i l phi_j)
        -(epsilon Q(l)/2)
          (e^(i(l+1)phi_j)+e^(i(l-1)phi_j))]d rho ->0, (HGR6)

where Q(l)=integral_(1<|u|<2)(1-cos(lu))psi(u)|u|^(-1-sigma)du.

Every weak limit of the angle distribution under a fixed nonnegative
test F must consequently have Fourier coefficients satisfying

    r_0=1,
    r_l=[epsilon Q(l)/(2a0 c_sigma|l|^sigma)]
                                      (r_(l-1)+r_(l+1)), l!=0. (HGR7)

This bounded sequence is unique: the map on the nonzero indices
has sup-norm contraction at most q, with the zero index fixed.
Existence follows from a weak angle-distribution subsequence for
any nonzero positive compact test. The same unique angle law occurs
for every such test. Hence, by linearity and bounded approximation,

    e^(i l phi_j) -> r_l weak-* in L-infinity(rho)     (HGR8)

for every fixed integer l. Compact phase cutoffs are removed only
after this bounded-character conclusion; no velocity moment is
needed for that removal. Monotone iteration of HGR7 gives r_l>=0
and in particular r_1>=epsilon Q(1)/(2a0 c_sigma)>0.

## HGR4. What the recurrence really supplies

Weak-star convergence HGR8 permits a deterministic subsequence j_n
whose centered characters have summably small pair inner products
under normalized rho. Explicitly, writing Z_j=e^(i phi_j)-r_1,
choose each next index so that
|integral Z_(j_n) conjugate(Z_(j_i))d rho_normalized|<=2^(-n)
for every i<n. The squared L2 norm of their N-term average is then
O(1/N). Along N=n^2 these bounds are summable, and the bounded
increments between consecutive square indices fill the gaps.
Therefore this subsequence satisfies

    N^(-1)sum_(n<=N)e^(i phi_(j_n)(x,v)) -> r_1
                                      for rho-almost every (t,x,v). (HGR9)

This is a legitimate actual-law phase law of large numbers. It is
not a spatial-only decoder. For each fixed x, orthogonality of the
distinct integer m_(j_n) on the velocity circle gives

    integral_0^(2pi) |N^(-1)sum_(n<=N)
                   e^(i[k_(j_n)x+m_(j_n)v])|^2 dv=2pi/N.

The same square-subsequence argument shows the set where this
average converges to the nonzero r_1 has Lebesgue-null velocity
sections for every x. It need not have singleton sections. Thus
HGR9 rigorously refines the singular phase carrier but does not
identify V, exp(iV), or an immutable tag from X.

The unresolved coding obligation is to control the joint high-order
phase structure sufficiently to prove uniqueness of those vertical
sections, or an equivalent actual-law decoder. Replacing HGR8 by
independence of a growing collection is unjustified. Nearby velocity
frequencies already violate that replacement through HGR3; a
growing-degree Bezout scheme must pay its own low-velocity beat
equations and transport costs.

## HGR5. Arithmetic quotient phases have an exact Haar block limit

There is a further constraint on a natural way to remove the
root-of-unity ambiguity of geometric velocity frequencies. Fix an
integer M>=3 and a transcendental real kappa with

    M<kappa<M^sigma,

which is possible when sigma>1. Put

    m_j=M^j+1,       k_j=floor(kappa^j),
    phi_j=k_j x+m_j v.

These still satisfy m_j<k_j=o(m_j^sigma), but the exact arithmetic
quotient is

    Psi_j=phi_(j+1)-M phi_j
         =(k_(j+1)-M k_j)x+(1-M)v.                   (HGR10)

For any fixed integer vector (a_0,...,a_L)!=0, its block combination
has velocity frequency (1-M)sum_r a_r, which is fixed, and spatial
frequency

    K_j=(kappa-M)kappa^j sum_(r=0)^L a_r kappa^r+O_(a,M)(1).

Transcendence makes the polynomial sum nonzero, hence |K_j| tends
to infinity. RTA4, with the fixed velocity factor included in its
L1 occupation test, therefore gives

    exp(i sum_r a_r Psi_(j+r)) ->0 weak-* in L-infinity(rho).

By trigonometric polynomial approximation, every FIXED finite block
(Psi_j,...,Psi_(j+L)) converges to product Haar measure, independently
of every fixed L1 occupation observable. This statement applies to
any actual law satisfying RTA, not merely an HPS shell construction.

In particular, treating the original adjacent phi digits as
independent with a biased phase law whose Fourier coefficients
satisfy r_1 r_M!=0 would predict a nonzero moment for exp(i Psi_j).
The exact RTA limit is zero. Thus the naive independent-phase
mechanism fails at the fixed degree M+1, even though each individual
transport ratio k_j/m_j^sigma tends to zero.

This block constraint does not rule out a measurable decoder based
on growing blocks or increasingly high degree. Asymptotic Haar
behavior of every fixed far-out block is compatible with information
stored in correlations whose complexity grows with the block index.
No uniform entropy, total-variation, or conditional-information
conclusion for such growing blocks is supplied by RTA alone.
