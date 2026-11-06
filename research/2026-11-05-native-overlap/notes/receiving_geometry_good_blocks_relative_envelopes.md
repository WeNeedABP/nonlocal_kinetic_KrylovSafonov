# Fixed late blocks with bounded minimum defect and relative envelope height

Date: 2026-11-05. Author: `/root/receiving_geometry`.

Claim status: **WRITTEN AUXILIARY PROOF; independent audit requested.**
This supplies a quantitative continuation interface for the new decaying
native source. It does not establish spatial coverage or the exact target.

## 1. Inputs and precise additional output

Use the two simultaneous native classical fields from the merged barrier
MTP, `native_overlap_merged_time_phase_barrier.md`, blob
`b44b21627a56a54f3dcba9c6a8ce1b21124ad63b`. On every prescribed finite
strip and all source compacts used below,

    h_(j,i)>=1,
    T h_(j,i)+L_(k_j)h_(j,i)<=a(t)+epsilon_j,
    a(t)=A/(2+t),       epsilon_j>=0, epsilon_j->0,

with the original even rows and actual full receiving values retained.
The normalized initial anchor heights are at most a fixed `M_0`.
Coercivity and the fixed-strip minimum bootstrap are those of GMT,
`native_overlap_global_minimum_time_budget.md`, blob
`a06780d2e1010f836d7fdf24fc3ac23a3c4d737e`.

Write the actual global phase minima and their nonnegative defects as

    m_(j,i)(t)=min_(x,v) h_(j,i)(t,x,v),
    r_(j,i)(t)=a(t)+epsilon_j-m_(j,i)'(t)>=0.          (GBR1)

GMT supplies locally Lipschitz minima at finite `j`, the exact scalar
identity, and the following bound at every minimizing phase point for
almost every time, with every receiving radius fixed before `j`:

    lambda int_(|q|<=R)
       [h_(j,i)(t,x,v+q)-m_(j,i)(t)] nu(dq)<=r_(j,i)(t).
                                                               (GBR2)

Its zero-gap essential-source passage is retained. No Borel row is
evaluated on a null contact set. The limiting defect is the full measure
`mu_i=a dt-Dm_i`, not just its absolutely continuous density.

The new statements below are:

* There are arbitrarily late **fixed** geometric blocks `[T,4T]` and
  native subsequences on which the sum of the two defect masses is bounded
  by one constant independent of `T` and `j`.
* A common actual prelimit time in `[T,2T]` initializes both colors on
  their respective minimum fibers, with a uniform excess integral after
  velocity rescaling by `T^(1/sigma)`.
* The actual selected NET ledger for the excess `h_(j,i)-m_(j,i)(t)`
  then has uniformly bounded height and finite-radius curvature on a time
  interval of length `T`, when the quadratic strength is
  `b=B T^(-2/sigma)`. This is uniform in `T` for fixed dimensionless
  parameters, while the absolute original heights remain `O(log T)`.

Here and below `sigma=2s`, `nu(dq)=|q|^(-d-sigma)dq`, and constants may
depend on the fixed original parameter tuple, `M_0`, and the explicitly
chosen dimensionless center and penalty bounds. They do not depend on a
native index.

## 2. A fixed-block selection that respects the native limit order

From (GBR1), positivity, and the initial anchors,

    int_0^H [r_(j,0)+r_(j,1)]dt
      <=2(M_0-1)+2A log((2+H)/2)+2epsilon_j H.       (GBR3)

Fix an integer `N>=1` **before the native index**, and take
`H=4^N` with the prescribed future buffer. Increase `j` so
`epsilon_j H<=1`. The intervals

    I_k=[4^k,4^(k+1)],       0<=k<N,

are disjoint up to endpoints, which carry no mass for finite `j`.
There are structural constants `C_0,C_1` independent of `N,j`, for
example `C_1=2A log 4` with a sufficiently enlarged `C_0` depending only
on `A,M_0`, such that

    sum_(k=0)^(N-1) int_(I_k)(r_(j,0)+r_(j,1))dt
       <=C_0+C_1 N.                                  (GBR4)

Choose once `R_0=4(C_0+C_1+1)`. Fewer than `N/4` of the blocks can
have summed defect larger than `R_0`: otherwise (GBR4) fails, since
`C_0+C_1 N<=N(C_0+C_1)` for `N>=1`.

For any prescribed integer `K>=0`, choose `N>2K+2`. Every sufficiently
large `j` therefore has a good block with index `k>=K`. There are only
finitely many candidate indices. The infinite pigeonhole principle
gives one fixed such `k` and a native subsequence for which

    T=4^k,
    int_T^(4T)(r_(j,0)+r_(j,1))dt<=R_0             (GBR5)

for every retained `j`.

Thus the block is fixed before the remaining native limit; it is not a
moving horizon tied to `alpha_j`. Taking `K` large produces arbitrarily
late fixed blocks, each with its own permitted subsequence. The argument
does not assert one previously selected subsequence works at every block
without a further diagonal selection.

If one instead starts with the already constructed all-finite-horizon
limits, the same counting argument applies to the positive measures
`mu_0+mu_1`. Use half-open blocks or shift endpoints to avoid atoms, and
retain the complete measures. The prelimit formulation above is enough
for the actual common-fiber initialization and avoids all endpoint
conventions for singular limiting variation.

## 3. Common-time natural-scale receiving initialization

By (GBR5), there is a set of measure at least `T/2` in `[T,2T]` on which
both minima are differentiable and

    r_(j,0)(s)+r_(j,1)(s)<=2R_0/T.                   (GBR6)

Choose one such common time `s_j`. For each color choose any actual
global minimizing point `(x_(j,i),v_(j,i))` at that time. The two
positions and velocities need not coincide. Put `Q_T=T^(1/sigma)`.
For a fixed dimensionless radius `R>=1`, (GBR2) at receiving radius
`(R+1)Q_T` gives

    int_(|u|<R+1)
      [h_(j,i)(s_j,x_(j,i),v_(j,i)+Q_T u)-m_(j,i)(s_j)]du
       <=K_R,
    K_R=2R_0 lambda^(-1)(R+1)^(d+sigma).             (GBR7)

Indeed the stable density on the physical receiving ball is at least
`[(R+1)Q_T]^(-d-sigma)`. Changing variables contributes `Q_T^(-d)`,
and `Q_T^sigma=T` cancels the `T^(-1)` in (GBR6).

Every parameter in this receiving ball is fixed before `j`. Uniform
fixed-strip confinement of the minimizing velocities supplies the
larger absolute source/receiver compact needed for the classical
passage. These are the literal receiving values on the same actual
prelimit minimum fiber, not unrelated epigraph recovery points.

For `|c|<=R`, set the physical center

    c_(j,i)=v_(j,i)+Q_T c,
    b=B/Q_T^2,       B>=1.

The CFE averaging argument, applied to the nonnegative excess in (GBR7),
gives

    D_(j,i)(s_j,x_(j,i),c_(j,i))
      :=inf_v {h_(j,i)(s_j,x_(j,i),v)-m_(j,i)(s_j)
                                           +b|v-c_(j,i)|^2}
      <=C_d[K_R+K_R^(2/(d+2)) B^(d/(d+2))]
      =:D_0(B,R).                                    (GBR8)

For completeness, on a dimensionless ball of radius `eta<1` about
`c`, one receiver has excess at most `K_R/(omega_d eta^d)`.
Its penalty is at most `B eta^2`. Optimize when the optimal `eta`
is below one and otherwise choose a fixed radius. This reproduces
the corrected CFE constant term as well as its sublinear power.

## 4. The selected envelope ledger relative to the actual minimum

For one color suppress subscripts and define the nonnegative profile

    e_j(t,x,v)=h_j(t,x,v)-m_j(t).

Its centered velocity differences are exactly those of `h_j`.
At an active input of

    D_j(t,x,c)=inf_v [e_j(t,x,v)+b|v-c|^2],

the excess and penalty are each at most `D_j`. Hence

    (delta_q^2 h_j)_-=(delta_q^2 e_j)_-
                  <=2 min(b|q|^2,D_j),
    int (delta_q^2 h_j)_- nu(dq)
                  <=C b^(sigma/2)D_j^(1-sigma/2).       (GBR9)

Fix a finite physical receiving radius `R_*` before `j`, and put

    P_(j,R_*)=int_(|q|<=R_*)(delta_q^2 h_j)_+ nu(dq).

The same original-row calculation and **selected** Euler continuation
as NET/RTP yield, for `s_j<=t<=s_j+T`,

    D_j(t)+c lambda int_(s_j)^t int P_(j,R_*) dmu_(j,u) du
      <=D_j(s_j)+int_(s_j)^t r_j(u)du
           +C b^(sigma/2) int_(s_j)^t D_j(u)^(1-sigma/2)du.
                                                               (GBR10)

Here `X_j'=int v dmu_(j,t)`, and `mu_(j,t)` is supported on actual
active inputs at `(t,X_j(t))`. No inequality is assigned to an
arbitrary convexified active flow.

The time dependence of `m_j` introduces no unproved differentiability
or quadrature step. In the finite-mesh proof use the ordinary classical
Taylor expansion of `h_j` and retain
`m_j(t_next)-m_j(t_current)` exactly. Those differences telescope.
The continuous source cap integrates to `int(a+epsilon_j)`; subtracting
the exact minimum increment gives `int r_j`, which is nonnegative.
Thus the discrete proof and its Bihari bound work even when the
derivatives `m_j'` have no uniform pointwise bound. The mesh is sent
to zero before the native index, as in NET. The same fixed-radius
continuity and zero-gap or bounded-excess adverse-tail arguments used
in NET/RTP apply to (GBR9) and the retained positive curvature.

The interval `[s_j,s_j+T]` lies in `[T,3T]`, so (GBR5) bounds its
defect mass by `R_0`. Consequently, with `q=1-sigma/2`,

    D_j(t)<=
      [(D_0(B,R)+R_0)^(sigma/2)
                      +C b^(sigma/2)(t-s_j)]^(2/sigma)
      <=[(D_0(B,R)+R_0)^(sigma/2)+C B^(sigma/2)]^(2/sigma)
      =:M_(B,R)<infinity.                              (GBR11)

This upper bound is independent of `T` and the native index. It also
bounds the total retained curvature in (GBR10), with a constant
depending on `B,R` and the fixed parameter tuple. All source and
velocity compacts required by the selected construction can be
chosen first using this bound and the fixed-strip minimum confinement.

The corresponding endpoint tube, for fixed `B` sufficiently large
in terms of `K_R,R_0`, is

    |v_active(t)-c_(j,i)|
       <=C Q_T [B^(-sigma/(d+2))+(t-s_j)/T]^(1/sigma),

    |X_j(t)-x_(j,i)-(t-s_j)c_(j,i)|
       <=C Q_T (t-s_j)
                      [B^(-sigma/(d+2))+(t-s_j)/T]^(1/sigma).
                                                               (GBR12)

The constants retain the fixed initial receiver bound. This is a
tube for at least one selected continuation at each center, not a
statement that the endpoint correspondence covers the tube.

## 5. Uniform receiving averages in the natural moving frame

The finite-radius argument of LNC applies to `e_j>=0`. For a fixed
dimensionless receiver ball `v_(j,i)+Q_T B_S`, all active inputs and
receivers have relative distance at most `Q_T C_*`, with `C_*`
depending on `B,R,S` and (GBR11). Choose
`R_*>Q_T C_*` before `j`. At every active source,

    e_j(u)<=(delta_(u-v)^2 h_j)_+ +2D_j.

Integrating this identity, (GBR10), and (GBR11) gives

    (1/(T Q_T^d)) int_(s_j)^(s_j+T)
       int_(v_(j,i)+Q_T B_S) e_j(t,X_j(t),u)du dt
       <=C_(B,R,S).                                    (GBR13)

The scaling is exact: the positive-curvature contribution contains
`(Q_T C_*)^(d+sigma)/(T Q_T^d)=C_*^(d+sigma)` because
`Q_T^sigma=T`. The remaining contribution is at most
`2|B_S|M_(B,R)`. The literal same spatial receiving fiber is retained
under each active-input average.

## 6. Limit order, the singular defect, and what is still missing

The order in Sections 2–5 is finite late-block range, fixed good block
and subsequence, fixed dimensionless parameters and physical receiving
radii, classical mesh limit, then native limit. The small MTP source
error is paid on that finite block. Initial times and minima can be
extracted in their fixed compacts; no index-dependent spatial compact
or infinite receiving radius is inserted.

If one writes (GBR10) directly for a limiting relative envelope, its
source is `mu_i=a dt-Dm_i`. A downward jump of `m_i` increases
`h_i-m_i` and uses the corresponding positive atom. Replacing this
measure by `a-m_i'` times Lebesgue measure would lose precisely that
payment. The prelimit derivation above keeps the whole measure through
the exact minimum increments.

Absolute heights satisfy only

    h_j(t,X_j(t),v_active)<=m_j(t)+M_(B,R)
                     <=M_0+A log((2+4T)/2)+1+M_(B,R),

which is finite for each fixed block but is generally logarithmic in
its location. Subtracting the minima does not remove their contribution
from the two-color complementary-deficit identity. A common-velocity
logarithmic near-collision comparison must retain `m_(j,0)+m_(j,1)`
unless an additional justified barrier cancellation is performed.

Moreover the two receiver balls in (GBR13) are centered at different
initial minimizing velocities. They can be replaced by one common
ball with a uniform dimensionless constant only if their rescaled
center separation is separately bounded. Even after that centering
issue is paid, (GBR12) supplies location control, not coverage or
positive-time coincidence. The known CFL/GEC obstruction remains
applicable to any attempt to assign this selected ledger to extra
convexified paths.

The concrete gain is an arbitrarily late fixed-block interface with
bounded **excess** height, full minimum-defect payment, and natural-scale
receiving averages. The next task is a genuine source-paid interaction
of those two budgeted families; no such interaction theorem is proved
here.

## Source and audit record

* MTP and GMT: exact versions in Section 1; GMT's minimum identity is
  independently reconstructed in this derivation at the classical level.
* NET: `../../2026-11-04-window/core_near_extremal_transport_envelope.md`,
  blob `a2df8ab8a4492258f59e4dff574ade80b5dc83b0`.
* RTP: `../../2026-11-04-window/challenge_receiver_transport_path_budget.md`,
  blob `4a656ef93b518a429a7f19045ce1d8b5c58e53ec`, with amended audit
  `4c259472ea588e9df82e57f0f37122d318580cd4`.
* CFE: `../../2026-11-04-window/regularization_contact_fibre_envelope_initialization.md`,
  blob `9a9e9563a5fdbd0bd2442dad76a7b28dd33ce0ee`, with audit
  `37c53471807fe146063a35f3f12ee634b747ce51`.
* LNC: `root_logarithmic_near_collision_budget.md`, blob
  `328b3ae71a3e28ce788c4cd4611d394df500bdce`, separately audited in
  `../audits/receiving_geometry_audit_logarithmic_near_collision.md`.
