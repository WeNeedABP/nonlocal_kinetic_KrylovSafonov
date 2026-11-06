# A full-class scalar common observation with linear near-meeting mass

Date: 2026-10-26. Authors: `/root` (fixed-count/common-channel proposal),
`/root/reset_translation` (reconstruction and exact record identities).
Status: complete auxiliary candidate, author checked; independent audit pending.

This is a full-kernel d=1 lower-record theorem. A fixed three-reset
comparison is used ONLY to certify that an ORIGINAL coupled law has a
positive-probability transverse crossing without a common observation.
Its pre-observation occupation then has near-meeting mass at least c*l.
At the first common ORIGINAL jump, both full receiving-fiber deficits
are paid linearly by the original gap delta. No finite-residual condition,
growing reset count, or final likelihood-cap restriction is used in this
record. The signed spatial upper comparison remains unproved.

Complete sources read: CG `crossing_geometry_20261026.md`, frozen
`2e834bee3e38b349695704c1b90e74898248dcb0`; RLM
`sharp_single_reset_likelihood_20261026.md`, frozen
`b43f2fa25dced7ab73272ad5b1c5f6265a262265`; LFD
`linear_fiber_deficit_observation_20261026.md`, frozen
`46e75c748cd18c5b2c2212a035d919add418e4b9`; SOR
`shared_original_reset_observation_20261026.md`, frozen
`654fa6062df76f8c2486359953d6faf76ab69f91`; and LON
`linear_original_nearmeeting_20261026.md`, frozen
`389d23913cf2931e80ebce1fe79250ed45a313ee`.
The actual approximation, essential-source, and exterior-value interfaces
are precisely LFD/SOR/SCI's, not a new raw measurable-process limit.

## LCO1. The coupled ORIGINAL law and its continued common clock

Use CG's d=1 constants T=40h<=1/8, g=13h, e=1/64, initial assumptions
t_star>=1/2, |x_i|,|v_i|<=1/2, and |x_0-x_1|<=h/8. Use the common exit
tau_ex from |X_i|<3/4 or |V_i|<3/4, retaining its triggering jump.
Let B=(-1/2,1/2), H_U=1_B/|B|, D=5/4, and take

    q=min{lambda D^(-1-sigma)|B|/8, 1/(16T)}>0.

On [g,T] before exit, reserve the common ORIGINAL channel

    j_c(u)=q H_U(u),       (V_0',V_1')=(u,u).

It is at most K_i/8 at each admitted marginal source. The first-only
and second-only original kernels are K_i-j_c, both at least 7K_i/8.
Their sum with the common channel restores each full original marginal
kernel K_i exactly. Outside [g,T] the common channel is zero.

For an original target solution, use LFD1's actual K_epsilon approximant
and its additive density a(w)=lambda|w|^(-1-sigma)-p(w),
p(w)=(q/|B|)1_{|w|<=D}. The remaining first-only and second-only kernels
are nonnegative finite densities, and an independent rate-q common
clock supplies the common jumps. This is the explicit nonexplosive
construction P^c in LFD1, with uniform original ellipticity and its
qualitative occupation absolute continuity.

For the geometric probability calculation CONTINUE this common clock
after its first event through T (unless the common domain stop occurs).
Every marginal generator remains original under this continuation.
For the later PDE observation stop at its first event theta. These are
two stopping uses of the same constructed law, not different kernels.

## LCO2. The fixed three-reset law retains the original marginal noise

On P^c add exactly CG's three preliminary reset stages: coordinate 1
toward zero on [0,h], coordinate 0 toward -1/2 on [h,2h], and coordinate
0 toward +1/2 on [12h,13h]. Each stage has rate log(24)/h and receiving
radius e, is disabled at its first tag, and occupies its own coordinate's
single-coordinate jump channel. Denote the resulting law R^c.

All stages precede the common observation window, apart from their
irrelevant deterministic endpoint. More conservatively, even if one
uses the lower bound K_i-j_c>=7K_i/8 throughout, the added/reference
joint-channel ratio is at most

    M_c=(8/7)M_pre,
    M_pre=[log(24)/h](2e)^(-1)lambda^(-1)(3/2)^(1+sigma).

RLM4 on the marked JOINT jump space therefore gives

    E_(P^c) Z^2<=A_c:=(1+M_c)^3,    Z=dR^c/dP^c.   (LCO2.1)

The jump space distinguishes first-only, second-only and common events;
the added density is zero on the common channel. Independence of the
physical coordinates is not used in this likelihood bound.

CG's original-noise estimates still hold under R^c. For each coordinate
the TOTAL ORIGINAL marginal compensator, including common events, is
the full increment-even K_i. Thus its symmetric small-jump compensation
has zero drift, its bracket has the same stable upper bound, and its
large-jump count has the same bound. Simultaneous original jumps may
create a cross variation BETWEEN coordinates, but CG uses only the two
individual maximal inequalities and their union bound. No estimate in
CG2--3 requires that cross variation to vanish. Added tags are still
sequential and have no simultaneous original event almost surely.

Consequently the original CG good-noise and three-tag argument yields

    R^c(E_good)>=3/4,

and every deterministic CG3 conclusion, including its positive lower
bound on W after g, holds on E_good.

## LCO3. A state-path crossing that excludes every common event

Let Y=X_0-X_1 and W=V_0-V_1 in the backward convention Y'=-W. Define C
using ONLY the physical paths through T by

    tau_ex>T;     Y(g)>=h;     Y(T)<=-h;
    13/32<=W(r)<=19/32 for every r in [g,T];
    |V_i(r)|<=35/64, |X_i(r)|<5/8 on [g,T], i=0,1.

This event contains E_good, by CG3. Every common event sets both
velocities to the same U, hence makes the post-jump W exactly zero.
The displayed lower bound on W therefore implies

    C subset {theta>T}.                            (LCO3.1)

The original right-continuous velocities at jump times are used in C.
The crossing is transverse and strictly monotone, so, for 0<l<=h,

    integral_g^T 1_{|Y(r)|<l}dr>=2l/(19/32) on C.   (LCO3.2)

Its endpoint equalities have zero time measure; the open strip causes
no change. Cauchy--Schwarz and LCO2.1 give

    P^c(C)>=9/(16A_c)=:p_c>0.                     (LCO3.3)

The event C is used only inside an unconditional occupation lower bound.
No original martingale or conditional independence assertion is made
under restriction to C.

## LCO4. An ORIGINAL pre-observation record of mass at least c*l

Let tau=min(theta,tau_ex,T). Define a positive measure mu_l on the actual
pre-observation source pairs by

    integral Phi dmu_l
      =E_(P^c) integral_g^T q 1_{r<tau}
                1_{|X_0(r)-X_1(r)|<l}
                Phi(r,X_0(r),X_1(r),V_0(r-),V_1(r-))dr.

Its mass is exactly the probability that the first common jump is
successful: it occurs before the exit and T with position separation
less than l. This is the first-event common-channel compensator identity.
LCO3.1--3 show

    m_l:=mu_l(1)>=q p_c [2l/(19/32)]=:c_obs*l.     (LCO4.1)

Also m_l<=1. No steering control acts under P^c; the three-reset law has
already been discarded after certifying LCO3.3. The measure uses the
same physical clock S=t_star-r and the same pair of nearby positions.

## LCO5. Both complete receiving fibers have linear original gap costs

Normalize the original classical observable so 0<=f<=1 on the required
whole strip, and include the actual approximant consistency error in
its backward drift bound eta. Suppose the initial low and high gaps
are at most epsilon_gap, and put

    delta=epsilon_gap+eta T.

Under P^c, BOTH marginal test generators are original. Their stopped
optional identities at tau, retaining the common jump or actual exit
jump, therefore give expected terminal gaps at most delta. Restricting
to the successful common event only decreases each nonnegative gap.
Since its receiving mark is the full uniform H_U, the exact compensator
identities of LFD3 give

    integral int_B H_U(u) f(S,X_0,u)du dmu_l<=delta,
    integral int_B H_U(u)[1-f(S,X_1,u)]du dmu_l<=delta. (LCO5.1)

Thus the SAME actual signed receiving-fiber action obeys

    integral int_B H_U(u)[f(S,X_1,u)-f(S,X_0,u)]du dmu_l
                         >=m_l-2delta.             (LCO5.2)

There is no likelihood factor in these identities and no receiving
Gamma square root. Both velocities physically become this U at the
same original event. For every nonnegative receiving weight bounded
by C H_U, the corresponding gap bounds are at most C delta.

Normalize the nonzero measure by m_l. Its complete receiving-fiber
deficits are then at most

    delta/m_l<=C delta/l,

and its mean signed spatial action is at least 1-C delta/l. In
particular l=delta^a for any fixed 0<a<1 gives a full-class d=1
polynomial-width record with both normalized deficits tending to zero.

## LCO6. Exact remaining upper comparison

The theorem supplies a particularly simple ORIGINAL-law same-clock,
same-U record: mass at least c*l, no controls in its final law, and
linear full-fiber deficit costs. It does not identify f at its two
positions, nor bound a contact transport derivative or an intervening
collision current. Ordinary continuity of each classical solution is
not a uniform upper bound at these varying widths.

There is no assertion that the common-coupled law is an independent
product law, that its normalized record inherits translation compactness,
or that its entire second path can be conditioned on without changing
the first law. The microscopic parameter is chosen after the desired
gap/width so LFD/SCI's consistency allowance is met. A raw infinite-rate
measurable martingale-problem limit is unnecessary for this lower-record
statement and is not asserted. The full target remains open.
