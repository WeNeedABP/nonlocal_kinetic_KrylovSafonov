# Native full-height operational laws from the exact sharp anchors

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **NHC35-contact**.
Status: **proved native instantiation of audited auxiliary results;
independent audit requested**.

The HSC35 receiving and source premises hold for the COMPLETE classical
native heights already constructed in ZBU32. In particular no additional
phase penalty is needed. A fixed structural running cost gives an
operational stable clock bounded by `3T+o(1)`, while paying the ACTUAL
unbounded terminal height. In dimension one these laws yield a
positive-probability same-physical-time spatial meeting of opposite
bounded-height paths. They do not yet yield phase meeting or a source
trace at that possibly singular meeting time.

## 1. Exact original fields and premise verification

Use the complete ZBU32 source

`research/2026-11-19-morning-continuation/notes/native_zero_birth_union_source_budget.md`,
blob `13364903477669cc33c67f721b252a011b191c57`, in particular
ZBU1--8 and ZBU12--13. Its opposite-anchor barriers come from MAP29,
`research/2026-11-18-morning-continuation/notes/native_marginal_anchor_barriers_asynchronous_path_ranges.md`,
blob `e9f02d2a93d73c5b5c2eb4af031deccbac603d63`.

After the common reflection use `Y=partial_t+v.grad_x`. Let the exact
sharp anchors satisfy `U(0,z_i)=i` and `d_0(z_0,z_1)=1`. A common
Galilean translation places both initial positions and velocities in a
fixed structural compact. Fix `0<T<=1/2` with the inherited future
buffer. At each sufficiently small fixed alpha, ZBU's classical fields
are

    F_(i,j)=h_(i,j)
      =[i+(1-2i)W_j+G_i+E_j]/alpha,                 (N1)

where the symbols G_i in this formula are ZBU's smooth additive
barriers, not an exponential feature. The cutoff correction E_j is
exactly ZBU6; it is retained at EVERY receiving point.

The source proves all of the following.

1. `F_(i,j)>=0` globally, with no exterior replacement.
2. Each complete F is C1 in time and position and C2 in velocity,
   with a fixed-stage growth bound
   `F(t,x,v)<=C_(alpha,j,R)(1+|v|^(2alpha))` on each finite frozen
   `(t,x)` strip. Choose alpha so `2alpha<sigma`.
3. On the growing original source box, the SAME source-even row k_j
   satisfies

       (Y+L_(k_j))F_(i,j)<=A_j,
       A_j=C_0+[h_j+C_cut M_j R_j^(-sigma)]/alpha,
       A_j -> C_0 as j -> infinity at fixed alpha.  (N2)

4. At the exact own anchor,

       0<=F_(i,j)(0,z_i)<=2 delta_j/alpha ->0.      (N3)

These are the original pointwise classical source statements, rather
than a new assertion at a selected singular limiting source.

For clarity, the HSC constant-row operator moduli also follow at each
fixed stage. On small marks the local C2 velocity bound dominates the
paired difference by C times |w| squared. On a fixed finite annulus,
the full receiving field is continuous in all required variables. On
the exterior, the displayed uniform sub-sigma growth makes the full
operator tail uniformly small over the compact sender strip. This
three-part argument proves continuity and a compact modulus for each
of the finitely many chosen constant-row operators. It does not assert
a modulus uniform in alpha or j, and none is needed: the observation
length and physical mesh are selected after this stage.

Thus N1 satisfies the explicit premises of HSC35,
`contact_full_height_stable_obstacle_and_natural_clock.md`, exact
`0e8249ad3d1424af7cec8284c31d0acd452aa368`, independently reviewed at
`395a0b5dd3c73faa00e961fa54b896e65350b6ad`.

## 2. Fixed structural rows and running cost

Fix once

    c=lambda/2,
    eta_0=lambda/4,
    M=Lambda-c,
    eta_1=lambda-c-eta_0=lambda/4,
    q>=C_0+1.                                      (N4)

For definiteness q can equal C_0+1. The actual physical law is the full
c-stable kinetic reference. Each paused auxiliary observation uses a
constant row with exact eta_0-stable floor and a finite symmetric
excess channel in `[eta_0,M]`, as in HSC. Consequently EVERY operational
piece has full velocity row between the structural constants

    lambda_*=min(c,eta_0),
    Lambda_*=max(c,M).                              (N5)

The label may select different obstacle policies in the two laws.
There is no common-Markov-family assertion here.

Fix a physical source radius R and height guard H. Use HSC's inner
physical guard `|x|,|v|<R, F<H/2` and outer frozen auxiliary domain
`|v|<2R, F<H`. Every forced-exit receiver has its full original F
reward. Choose j sufficiently large that all actual live source and
buffer boxes lie inside ZBU's source-valid box, that A_j<=C_0+1, and
that N3 is as small as required. Then choose the finite excess cells,
observation length and physical mesh so the HSC integrated error
epsilon tends to zero. These choices may depend on alpha and j.

Let `H_0=E F(initial)` and

    K_j=H_0+(A_j+q)T+epsilon.

HSC gives on the actual stopped law

    E F(true terminal)
       +eta_1 E int_physical P_F dt
       +E sum W+q E U_aux<=K_j,                    (N6)

    E int_physical N_F dt
       <=[qT+(eta_0/eta_1)K_j+epsilon]/M.          (N7)

The full physical original material and collision actions have the
same structural finite bounds furnished by HSC. No height receiver,
negative curvature, auxiliary duration, or exit overshoot is deleted.

Writing `U_op=t_terminal+U_aux`, N6 implies

    E U_op<=2T+(H_0+A_j T+epsilon)/q.

In the prescribed fixed-alpha classical/stage limit,

    limsup E U_op<=2T+C_0 T/q<=3T,                 (N8)
    limsup K_j<=(C_0+q)T<=2qT.                    (N9)

Both constants are independent of alpha, R and H. In particular, the
choice of q need not be enlarged after choosing R. The global original
barrier source C_0 in ZBU is what removes that potential circularity.

## 3. Actual-height and box failures

On every completed, nonexited path, all physical and auxiliary original
heights remain below H. A first height-guard exit, including one sampled
by an unbounded stable mark, has actual terminal F at least H/2. Hence

    P(height exit)<=2K_j/H.                        (N10)

This is a genuine unscaled original-height statement. It is stronger
than only retaining a bounded exponential feature at a fixed loss
threshold. In particular the true terminal height itself remains
integrable by N6, even on the height-failure event.

The row bounds N5 and finite expected operational clock permit SRT35's
full stopped large/small mark maximal estimate. With the bounded
initial phases and T<=1/2, a sufficiently large source or auxiliary
velocity-box exit requires an operational velocity deviation at least
a structural multiple of R. Thus

    P(box exit)<=C (E U_op) R^(-sigma),              (N11)

after enlarging R by a fixed initial-state constant. One may equivalently
use any of the subcritical moment estimates in SRT35. Actual exit marks
are included. Position is constant during auxiliary motion and obeys
`dX=V dt` during physical motion, so its radius is controlled by
`|X_0|+T sup|V|`; this is why a velocity maximal estimate controls the
joint box event.

Choose R and H first to make the right sides of N10--11 smaller than
any prescribed structural error. Then take the classical and finite
construction errors sufficiently small. There is no operational-clock
cap and no hidden premature stopping event other than the declared
actual source/height exits.

## 4. Native tag and actual bounded-height separation

If desired define the bounded original features

    mathcal_G_(i,j)=exp[-alpha F_(i,j)/2].           (N12)

On a completed path with no height exit, these satisfy
`mathcal_G_(i,j)>=exp(-alpha H/2)` at EVERY actual physical and
auxiliary point. ZBU13 also gives globally

    mathcal_G_(0,j) mathcal_G_(1,j)
       <=exp[-(2exp(-c_0 alpha)-1)/2].              (N13)

The fixed-height good paths therefore retain opposite native tags as
alpha tends to zero. HSC's exponential Bregman argument also pays full
physical original/reference feature energies and sampled auxiliary
Snell-feature energy at order alpha. It does not automatically pay
the complete within-interval original feature energy on paused motion.

There is an additional deterministic separation which is sometimes
useful. Suppose at the same time two actual source-valid phase points
z^0,z^1 satisfy `F_(0,j)(z^0),F_(1,j)(z^1)<=H`. ZBU12 gives

    W_j(z^1)-W_j(z^0)>=1-2alpha(H+c_0).

Inside the classical approximation box, the exact unit sharp modulus
of U gives

    1-2alpha(H+c_0)-2delta_j<=d_0(z^0,z^1)^alpha.   (N14)

At fixed H, for small alpha and then sufficiently accurate j, this
forces `d_0(z^0,z^1)>=exp[-C(H+c_0+1)]`. This does not force separation
of their spatial coordinates: the velocities may supply that gap.

## 5. Scalar spatial meeting with fixed original heights

For d=1 and distinct initial positions `x_0<x_1`, choose a fixed cut m
between them. Apply audited CTS35 to each of the two actual operational
laws, using N5 and an upper bound `3T+1` in N8. CTS gives a positive
structural p_* for

    P(premature or X^0_T>m)>=p_*,
    P(premature or X^1_T<m)>=p_*.

Here X_T is used only on completed paths; the orientation or cut can
be reflected/translated in the CTS statement. Now choose R and H so
N10--11 and the remaining finite-stage errors make each premature
probability at most p_*/4. Both completed endpoint events then have
probability at least 3p_*/4. Couple the two entire laws independently.
With probability at least `(3p_*/4)^2`, they both complete and their
terminal spatial order is reversed. Their spatial paths, parametrized
by the common PHYSICAL time, are continuous, including all frozen-time
auxiliary intervals. Consequently they meet at some common physical
time in (0,T).

Every point of both completed paths in this event has its OWN original
height below the SAME fixed H, independent of alpha. Auxiliary pause
levels cause no problem: X is constant on those levels and any actual
live endpoint velocity there still has its own height below H. The
coupling need not make this meeting time a stopping time of either
marginal filtration; maximal height retention was proved for each
whole marginal path before coupling.

This proves an actual bounded-height spatial meeting, not merely a
meeting after an uncontrolled source extension or a high-height
exception. It does not identify the two velocities. By N14, they must
in fact remain quantitatively separated in velocity at such a meeting.
The physical receiving-curvature bounds N6--7 are ordinary-time
occupation bounds and cannot be evaluated automatically at this
possibly singular time. Obtaining a paid receiving comparison at the
meeting, or a genuine phase/occupation communication theorem, remains
the unresolved mathematical obligation.
