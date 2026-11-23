# A two-dimensional common reset rule can correct one jump

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **SJD35**.
Status: **written auxiliary candidate; independent audit requested**.

The first complete candidate is preserved unchanged in
`communication_two_dimensional_single_jump_decoder_21fd9952.md`, exact
`21fd9952f7f4f1fa4854bcb09d943cbd4da6045d`. This revision makes the
boundary-window small-mark error literal; the construction is unchanged.

This is a countertest to a generic communication theorem based only on
constant stable motion, one common state reset kernel, small barycentric
velocity-reset variance, and maximal retention in one smooth common
field. It is NOT a native PDE example. Its resets are not contact kernels
of the displayed plateau fields. Section 10 states that obstruction
explicitly. No conclusion about the target Holder problem follows.

The construction uses d=2 and any fixed 0<sigma<1/1000. The small order
is chosen to make deliberately coarse polynomial estimates compatible;
no sharp order threshold is asserted.

## 1. Statement and exact laws

Fix a positive constant stable intensity c. Let J be the isotropic
two-dimensional symmetric stable process with Levy measure

    c |w|^(-2-sigma) dw.

Write Delta=1/N, r=Delta and L=Delta r=Delta^2. The two lattice offsets
are

    a_0=(0,0),       a_1=(1/2,sqrt(2)/4).

Choose a fixed R sufficiently large, and stop every law at T=1 or its
first true velocity exit |V|_infty>R. Position may additionally be stopped
at |X|_infty>R+2; that exit cannot precede the velocity stop from the
initial points below. Every actual exit receiver is retained.

There are smooth functions g_N(t,x,v) in [-1,1] and ONE Borel velocity
reset kernel K_N(t_j,x,v;du), j=0,...,N-1, such that:

* K_N fixes x, has mean velocity v, and every reset displacement has
  Euclidean size at most sqrt(2)r.
* Starting respectively from (0,0) and (L a_1,0), use this same kernel
  at the deterministic reset times, and dV=dJ, dX=Vdt between resets.
  Denote these laws Q_0,Q_1 and their true stops by tau.
* With s_0=+1 and s_1=-1,

    Q_i(exists t<=tau with g_N(t,X_t,V_t)!=s_i)<=epsilon_N,
    epsilon_N -> 0.                                      (SJ1)

  This includes pre-reset states, post-reset states and actual exit
  receivers. The field is frozen at its true stopping value after tau.
* The expected total reset square is at most r^2/(2Delta)=Delta/2.
  Consequently its reset martingale M satisfies

    E sup_(t<=tau)|M_t|^2<=2Delta,                         (SJ2)

  and the same-noise untouched stable reference obeys exactly
  V-V_ref=M, X-X_ref=int M up to and including the true exit.
* The actual-calendar-time spatial occupations

    m_i(dt,dx)=E_(Q_i)[1_(t<tau) dt delta_(X_t)(dx)]

  have masses bounded below by a fixed positive constant, but their
  quadratic overlap tends to zero. Their initial positions tend to the
  same point and both reference laws tend to the same constant stable
  kinetic reference.

No label or past-history argument occurs in K_N. The field and kernel
depend on N, as is allowed in this auxiliary uniform-comparison test.

## 2. First construct the two externally labelled laws

For a in {a_0,a_1}, define P_a by barycentrically rounding the forecast

    B_j=X_(t_j)+Delta V_(t_j-)

to the four corners of its containing square in L(Z^2+a). Round each
coordinate independently with the usual unbiased adjacent-point rule,
obtaining Y_j, and set

    V_(t_j)=(Y_j-X_(t_j))/Delta.                            (SJ3)

Every coordinate increment is centered with variance at most r^2/4;
the total variance is at most r^2/2. Between resets use the SAME full
stable law and exact kinetic drift. Initially X_0=L a and V_(0-)=0,
so the first reset is the identity. Fresh rounding uniforms are independent
of future stable increments. These finite laws require no rough SDE
existence theorem.

Under the same stable noise and rounding uniforms the two P_a laws are
exact translates by L a_1 in x, with identical velocity processes and
identical velocity stopping times. The external labels will be removed
in Section 8, after the common decoder has been constructed.

At every later mesh time the literal forecast identity is

    X_(t_j)=Y_(j-1)+I_j,
    I_j=int_(t_(j-1))^(t_j) [J_s-J_(t_(j-1))] ds.           (SJ4)

## 3. Scales and a high-probability one-jump description

Set

    eps=Delta^250,       delta=Delta^20,       rho=Delta^200,
    K=C_R/r,
    omega=Delta rho^2/K.                                  (SJ5)

Increase the fixed C_R so all live base velocities and all receivers
with |v|_infty<=R+2 have normalized magnitude well below K. Integer
indices below are restricted by a harmless fixed multiple of K.

Since sigma<1, the small marks |w|<=eps have finite absolute variation
S_eps on [0,1], with E S_eps<=C eps^(1-sigma). Thus

    P(S_eps>rho r/C)<=C eps^(1-sigma)/(rho r).              (SJ6)

The marks |w|>eps form a finite Poisson process of rate at most
C eps^(-sigma). The probability that some mesh cell contains two such
marks, or that two adjacent cells each contain one, is at most

    C Delta eps^(-2sigma).                                (SJ7)

This follows by counting ordered pairs of marks at temporal distance
at most 2Delta. No independence between reset states is used.
The probability of a large mark within omega of any reset time is at
most C eps^(-sigma)omega/Delta. We exclude this event when gluing the
decoder smoothly in time.

On the complement of these events, a cell either has no large mark or
has one large mark and its preceding cell has none. The small-mark
perturbations in every normalized formula below have size at most C rho.
This is a consequence of SJ6 on the full sample path, rather than an
unjustified union of per-cell probability bounds.

For t=t_j+theta Delta in a given cell introduce

    y=V_t/r,       z=X_t/L-theta y  modulo Z^2.             (SJ8)

There are three useful geometric descriptions, with actual integer
indices bounded by K:

* If the current cell has no large mark, SJ3 gives
  z+y=a modulo Z^2, up to C rho. This is the forecast plane P_a.
  A large mark in the preceding cell is allowed here.
* If neither the current nor preceding cell has a large mark,
  y=n and z=a modulo Z^2, up to C rho. These are the clean points C_a.
* If the current cell has one large mark w at fractional time tau,
  and the preceding cell has none, put j=w/r. After this mark,

       y=n+j+O(rho),       z=a-tau j+O(rho) modulo Z^2.     (SJ9)

  Before the mark the clean description holds. Formula SJ9 follows
  directly from SJ4; in particular the previous small I_j/Delta is
  part of the stated O(rho) error.

Define the closed one-jump sheet S_a by allowing every |n|<=K and
every 0<=u<=1 in

    y=n+j,       z=a-u j modulo Z^2.                       (SJ10)

We deliberately allow future fractional jump times u>theta in the
decoder. This enlarges its competing sheet, so the following estimates
are conservative. All sheets are considered in a fixed enlarged
normalized velocity box; no unbounded family of base indices is hidden.

## 4. Quantitative separation of the two one-jump sheets

We prove the bound needed when an actual mark has |j|>=delta/C.
Condition on its cell's pre-jump integer base n. An actual point of
S_a can be within C rho of the opposite S_b only if, for some integers
A-(a-b) and D with |A|+|D|<=C K, and some u in [0,1],

    |A+(u-tau)j+u D|<=C rho.                              (SJ11)

The source of A is the integer spatial representative, and D is the
difference of the two integer base velocities. Thus there are at most
C K^4 pairs (A,D). There is no factor involving the much larger absolute
spatial lattice index R/L: it cancels modulo Z^2.

Put h=rho^(1/4). If |u-tau|<h, SJ11 implies

    |A+tau D|<=C(rho+K h).

For D=0 this is impossible for small Delta, because a-b is not an
integer vector. For D!=0, one integer coordinate of D has absolute
value at least one, so the allowed tau set for each pair has length at
most C(rho+K h). Summing pairs bounds this near-diagonal contribution
by C K^4(rho+K h).

If |u-tau|>=h, then j lies within C rho/h of the curve

    j(u)=-(A+u D)/(u-tau).

On each side of its omitted pole this curve has total length at most
C K/h^2. The area of its C rho/h tubular neighborhood in R^2 is at
most C[K rho h^(-3)+rho^2 h^(-2)]. Summing pairs gives a bound by
C K^5 rho^(1/4), after harmless enlargement for small Delta.

Under the change of marks w=rj, the UNCONDITIONAL Levy intensity is

    c r^(-sigma)|j|^(-2-sigma) dj.

On |j|>=delta/C its density is at most
C r^(-sigma)delta^(-2-sigma). Integrate tau over each cell and then
sum the cells; their total physical length is one. The preceding
uniform calculation proves that the probability of any such wrong-sheet
encounter is at most

    C r^(-sigma)delta^(-2-sigma)K^5 rho^(1/4).             (SJ12)

For the near-diagonal part one can instead use the total mark intensity
C r^(-sigma)delta^(-sigma); the coarser bound SJ12 still dominates it.
The estimate applies uniformly to every admitted past reset history.
It can equivalently be obtained by compensating the count of offending
marks. We have not conditioned their mark density on the very small
cutoff eps, which would introduce a false eps^(-2) loss.

## 5. Priority strata and their exceptional events

A decoder must protect sufficiently small current marks; the opposite
one-jump sheet may pass through a clean point. Use the following smooth
priority hierarchy: clean points C_a at width delta, forecast planes P_a
at width rho, and finally the sheets S_a at width rho.

Small current marks |j|<=delta/C stay within the clean own-color tube
throughout the cell. For larger current marks exclude SJ12, and also
exclude encounters with the opposite clean tube or opposite forecast
plane. These additional probabilities have better bounds:

    P(wrong clean encounter)<=C r^(-sigma)delta^3,
    P(wrong forecast-plane encounter)<=C r^(-sigma)rho^2. (SJ13)

Here are direct checks. A wrong clean encounter forces j within C delta
of a nonzero integer vector m and tau j within C delta of a fixed
noninteger offset modulo Z^2. For each m the allowed tau measure is
at most C delta, the mark ball has area C delta^2, and the intensity
is bounded by C r^(-sigma)|m|^(-2-sigma). Summation over all nonzero
m converges. The m=0 case is excluded by the offset separation.

A wrong forecast plane requires (1-tau)j near the opposite offset
modulo Z^2. Change variables k=(1-tau)j: the intensity becomes

    c r^(-sigma)(1-tau)^sigma |k|^(-2-sigma)dk.

The opposite-offset lattice is bounded away from zero, and its rho-tubes
have total weighted integral at most C rho^2. This proves the second
bound without a first-moment assumption on the full stable process.

At a mesh boundary use both one-sided forecast planes

    P_a^-: X/L=a modulo Z^2,
    P_a^+: X/L+V/r=a modulo Z^2.                           (SJ14)

Clean points agree in both descriptions. A current one-jump pre-reset
state can be close to the wrong P^+ only if (2-tau)j is near the opposite
offset; its weighted tube bound is again C r^(-sigma)rho^2 because
1<=2-tau<=2. A quiet cell after a preceding one-jump cell can conflict
with the wrong one-sided plane only through plus or minus (1-tau)j,
already covered by the same estimate. A post-reset state belongs to
its own P^+ exactly. Thus the union of P^- and P^+ can be given priority
at boundaries without deleting an unpriced boundary branch.

For the old one-jump sheet at a boundary use z=X/L-y, the left endpoint
of SJ8. Its competition with the opposite sheet is still SJ11. A
one-jump sheet meeting a wrong priority plane is covered by the explicit
plane exceptions just counted. In the omega boundary windows,
deterministic ballistic motion changes these normalized expressions by
at most C K omega/Delta=C rho^2, in addition to the already budgeted
O(rho) small-mark perturbation from SJ6. Large marks in those windows
were excluded in Section 3. Both errors are covered by the enlarged
C rho safety widths above.

## 6. A smooth common decoder, including full exit receivers

Here are details ensuring that the geometric classifier is ONE smooth
field, not an externally supplied color or a time-discontinuous lookup.

In the coordinates (y,z) take smooth bumps C_a,P_a,S_a which are one
on appropriately enlarged inner tubes and zero outside slightly larger
outer tubes. They can be made by mollifying distance cutoffs on
R^2 times T^2. The fixed numerical tube factors are absorbed in SJ12--13.
Their first derivatives are bounded by C/rho or C/delta in these
normalized coordinates, independently of the number of sheet pieces.

For two bump values u_0,u_1 in [0,1] set

    cover(u)=u_0+u_1-u_0u_1,
    score(u)=u_0-u_1.

Then score(u)+(1-cover(u))h belongs to [-1,1] for every h in [-1,1].
It is exactly the own sign if the own bump is one and the opposite
bump is zero. Apply this formula successively to clean bumps, plane
bumps and the sheet score S_0-S_1. This gives a smooth decoder F(y,z)
in [-1,1]. On every good path it is exactly s_i: a quiet cell is
covered by its own plane; a tiny current mark is covered by its own
clean tube; a larger current mark has its own sheet bump one and all
opposite active bumps zero by SJ12--13. Intermediate values of own
priority bumps do not change that conclusion.

Inside a cell use F(V/r,X/L-theta V/r). This is exactly constant along
every ballistic segment, even away from a good path, because both its
arguments are kinetic first integrals. Near each boundary construct the
same priority formula using SJ14, the common clean points, and the old
sheet with z=X/L-V/r. Use a smooth time partition which is identically
the boundary formula close to the reset time and the cell formula away
from its omega window. Both formulas equal the same sign on good paths
through their overlap. The resulting field is smooth across the reset
times as well. Ordinary smoothing of distance cutoffs is performed only
after the fixed finite geometry has been declared.

The remaining issue is a true exit jump with arbitrarily large velocity.
It is handled explicitly, not discarded as a receiving tail. A first
large jump whose current and preceding cells were quiet has a clean
pre-jump position

    X/L=k+a+theta n+O(rho),       |n|<=K.                   (SJ15)

The two clean SPATIAL line families have a uniform separation

    dist(a_1+k+theta m,0)>=c/K^2,
    |m|<=2K, 0<=theta<=1, k in Z^2.                       (SJ16)

For m_1!=0, take the determinant with m. After multiplication by four
its value is an integer minus sqrt(2)m_1. The elementary quadratic
irrational bound |p-sqrt(2)q|>=c/(|q|+1), followed by division by |m|,
proves SJ16. If m_1=0, the half-integer first coordinate gives a fixed
separation. The case m=0 is immediate. Here rho is much smaller than
K^(-2).

Choose a smooth spatial decoder E(t,x) equal to s_i on the C rho tubes
of these two clean line families. One explicit construction takes finite
unions of smooth torus bumps centered at a+theta n, |n|<=K. Because n
is integer, these bumps are smooth and periodic in theta modulo one,
including across all mesh boundaries. SJ16 keeps their opposite-color
supports disjoint.

Keep the phase decoder for |v|_infty<=R+1, use E(t,x) for
|v|_infty>=R+2, and interpolate smoothly in between. A first huge exit
jump does not change x, so SJ15 gives the correct exit tag irrespective
of its mark size. In the interpolation region the bounded-receiver
one-jump decoder and the spatial decoder both give that tag. A huge
exit after another large mark in the current or preceding cell is
already in SJ7. The decoder is now smooth, bounded and defined on the
complete velocity receiving space. There is no omitted exit mass.

## 7. Probability ledger and parameter verification

For either external law, the probability that the smooth field just
constructed ever differs from its own sign, including the true exit,
is at most a fixed constant times

    Delta eps^(-2sigma)
    +eps^(1-sigma)/(rho r)
    +eps^(-sigma)omega/Delta
    +r^(-sigma)delta^3+r^(-sigma)rho^2
    +r^(-sigma)delta^(-2-sigma)K^5 rho^(1/4).               (SJ17)

All estimates were uniform in its admitted past, and only finitely many
reset times are used. Substitution of SJ5 gives powers bounded by

    Delta^(1-500sigma),
    Delta^(49-250sigma),
    C_R Delta^(401-250sigma),
    Delta^(60-sigma),
    Delta^(400-sigma),
    C_R Delta^(5-21sigma).                                (SJ18)

Every exponent is positive for the stated 0<sigma<1/1000. Thus SJ17
tends to zero. Constants may depend on the fixed order, intensity and
source bound R; the claim does not require uniformity as sigma tends
to zero. In particular, no probability-one event requiring suppression
of all stable jumps over the horizon has been used.

## 8. Remove the external label by a common phase kernel

At reset time t_j define K_N to use the a_0 forecast rounding if
g_N(t_j,x,v)>0, the a_1 forecast rounding if g_N(t_j,x,v)<0, and the
identity kernel if g_N=0. This is a Borel kernel of the actual phase
and calendar time alone. It preserves the velocity mean on every state
and has the same bounded conditional variance everywhere.

Couple Q_i and P_(a_i) using the same initial point, stable noise and
rounding uniforms. Until the first live pre-reset point where the common
field has lost its own sign, their kernels and complete paths coincide.
Finite induction therefore bounds the full stopped-path coupling error
by SJ17. On its complement the entire field trace, including exit values,
equals its own sign. This proves SJ1 and the common-kernel assertion.
No information about the initial color is passed to this new kernel.

The variance estimate holds on all its branches, including classifier
failure branches; its proof uses only the global adjacent-rounding bound.
It is therefore stronger than transferring an expected variance from a
high-probability coupling event. Orthogonality and Doob give SJ2.

## 9. Same-clock spatial separation and nontrivial surviving mass

Use the literal two-forecast formula in every later cell:

    X_t=(1-theta)Y_(j-1)+theta Y_j
                              +(1-theta)I_j+I_(j,t).

At an ordinary live time, except for probability at most
C Delta eta_0^(-sigma), the previous and current stable increments
have supremum at most eta_0. Choose eta_0=Delta^5. The position then
lies within C Delta eta_0 of the clean spatial lattice

    L[k+a+theta n],       |n|<=C_R/r.

SJ16 separates the two entire tube families at every theta, since
Delta eta_0=Delta^6 is smaller than c L/K^2, of order Delta^4.
The initial cell costs at most Delta in occupation. Thus each external
occupation lies in its own disjoint measurable tube family except for
mass at most C[Delta+Delta^(1-5sigma)]. The common-kernel coupling adds
at most C epsilon_N to that error.

For disjoint tube sets E_0,E_1,

    int min(dm_0,dm_1)<=m_0(E_0^c)+m_1(E_1^c).

The quadratic overlap is no larger than this minimum overlap, so it
tends to zero. These are measures of the ACTUAL pair (t,x); no calendar
coordinate is erased.

Choose the fixed R initially so that the untouched stable reference
has a fixed positive probability of sup_(t<=1)|J_t|_infty<R-2.
This probability is positive for sufficiently large R because the
sample paths are bounded on the compact horizon. SJ2 shows that the
contact-free reset perturbation exceeds one with probability tending
to zero. Hence the common laws survive the full horizon with a fixed
positive probability, and their spatial occupation masses are bounded
below. The full receivers at other true exits remain in SJ1 and SJ2;
survival is not obtained by conditioning and renormalizing the law.

## 10. Native-field/resource interpretation and exact exclusion

For any fixed kappa>0 define complementary smooth bounded fields

    G_0=exp[-kappa(1-g_N)/2],
    G_1=exp[-kappa(1+g_N)/2].

Their product is exactly exp(-kappa); on the good color-i path G_i=1.
One may additionally stop at the first departure from the own plateau,
with its actual receiving value retained. This is an honest optional
stop, and its probability before the physical stop tends to zero.
Before it, YG_i=0 and the complete positive curvature is zero. The
full negative curvature is the rate of the nonnegative jump loss from
G_i=1. Its compensator identity gives

    E int_before_stop N_i dr
           <=C P(own plateau is ever lost before the physical stop)
           <=C epsilon_N.                                (SJ19)

Indeed every stable jump before the first loss has zero field increment,
except possibly the final loss jump, whose actual decrement is bounded.
The same assertion includes a physical exit jump; a continuous plateau
exit has zero decrement. The complete original-order jump energy and
squared reset-feature increments have the analogous bound. No small
receivers or exit receivers are omitted in this optional calculation.
This paragraph is only a resource statement UP TO THAT DECLARED STOP;
it asserts no uncontrolled expected action on a rare post-failure branch.

These resources do NOT make the resets genuine contacts. At a point
where G_i=1, a genuine quadratic contact reset would satisfy

    E[G_i(after)-G_i(before)]=W+(q/2)E|Delta V|^2.

The left side is nonpositive while both terms on the right are
nonnegative. Thus its variance would have to vanish. The forecast
rounding here generally has positive variance, so it is not that
contact kernel for these plateau fields. Moreover, at such a plateau
source (Y+L_k)G_i=-L_k(1-G_i)<=0; no global original native inequality
with its positive birth and vanishing prescribed source has been proved.
The original-source and genuine-contact hypotheses of RSC/CMC therefore
remain substantive and are not contradicted by this construction.

The positive content of SJD35 is narrower and precise: in two dimensions,
one common phase-state barycentric kernel can preserve a fine label
maximally while its velocity-reset quadratic variation tends to zero
and the same-calendar-time spatial occupations separate. FMT35's
single-jump coalescence mechanism is dimension sensitive; it cannot be
extended to this generic higher-dimensional class without extra native
structure. CFD35's particular nearest-offset decoder is a different,
one-dimensional code and is not contradicted.
