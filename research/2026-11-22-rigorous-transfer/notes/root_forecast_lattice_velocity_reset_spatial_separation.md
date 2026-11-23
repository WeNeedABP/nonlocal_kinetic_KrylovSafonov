# Forecast-lattice resets: small velocity variance can separate same-time spatial occupations

Date: 22 November 2026. Author: `/root`.
Identifier: **FLR35-countertest** (window-qualified; unrelated to earlier FLR identifiers).
Status: **written auxiliary counterexample; independent audit requested**.

This is a counterexample to a generic spatial-occupation stability claim for
constant stable kinetic evolution plus small mean-zero velocity resets.
It is NOT a counterexample to the exact classical PDE target. In particular
no bounded original source, native complementary-height construction, or
genuine smooth contact representation is claimed for these resets.

## 1. Exact statement and parameter range

Fix dimension one, a stable order `0<sigma<1`, a constant `lambda>0`, and
horizon one. Let J be the symmetric stable Levy process with generator

    L_lambda phi(v)=lambda PV int [phi(v+w)-phi(v)] |w|^(-1-sigma) dw.

There are two sequences of finite kinetic hybrids, indexed by `a=0,1/2`,
with the SAME initial state `(X,V)=(0,0)` and the SAME constant reference
noise J. Between deterministic reset times they obey

    dX=V dt,       dV=dJ.

At each reset only V changes, and its conditional mean is unchanged.
Writing M^a for the sum of reset increments, the exact coupling is

    V^a=J+M^a,       X^a=int_0^t (J_s+M_s^a) ds.           (F1)

The total expected reset quadratic variation tends to zero, uniformly in
time, so these paths approach the untouched constant reference in the
L2 norm of their DIFFERENCE, including the supremum in time. Nevertheless
their time-retaining spatial occupation measures

    m_a(dt,dx)=dt Law(X_t^a)(dx),      0<t<1,

become asymptotically mutually singular. More precisely, their quadratic
overlap tends to zero:

    int [dm_0/d(m_0+m_1/2)] [dm_1/2/d(m_0+m_1/2)] d(m_0+m_1/2) ->0.  (F2)

Each occupation also becomes maximally separated in total variation from
the untouched reference occupation. Total variation here is the norm
`sup_{|phi|<=1}|int phi d(mu-nu)|`; its maximum for probability measures
is two. Position is continuous in every hybrid, including at all resets.

Choose exponents

    1/2<p<1/(2 sigma),       2p<b<1/sigma.                 (F3)

This open range exists precisely for the present restriction sigma<1.
No assertion for sigma>=1 follows from this construction.

## 2. The literal martingale reset

Let N tend to infinity through positive integers and put

    Delta=1/N,    r=Delta^p,    L=Delta r,
    eta=Delta^b,  e=Delta eta,    t_j=j Delta.

Use the spatial lattice `L(Z+a)` for color a. At t_j, j=0,...,N-1,
given the actual pre-reset state, form its one-step ballistic forecast

    B_j=X_(t_j)+Delta V_(t_j-).

Choose the two adjacent lattice points bracketing B_j, and sample Y_j
between them with the unique barycentric probabilities satisfying

    E[Y_j | pre-reset past]=B_j.

If B_j is already a lattice point, choose that point. Then set

    V_(t_j)=(Y_j-X_(t_j))/Delta.                            (F4)

At j=0 the pre-reset velocity is zero. The reset randomizers are fresh
and independent of future Levy increments. Hence the reset increment

    Delta V_j=(Y_j-B_j)/Delta

has conditional mean zero, absolute value at most r, and conditional
second moment at most r^2/4. This is a finite, explicitly measurable
construction; there is no unspecified limiting martingale problem.

Consequently M^a is a square-integrable discrete-jump martingale with

    E sum_j |Delta V_j|^2 <= N r^2/4,
    E sup_(t<=1) |M_t^a|^2 <= N r^2=Delta^(2p-1) ->0.       (F5)

The stable process itself need not have a finite second moment. F5 concerns
only the added reset martingale. Equation F1 proves exactly the same L2
maximal bound for the velocity difference from reference and, by integration,
for the position difference. No original rough coefficient is present.

## 3. Where the positions lie for most ordinary times

For j>=1, define the actual integrated noise in the preceding interval

    I_j=int_(t_(j-1))^(t_j) [J_s-J_(t_(j-1))] ds.

The forecast definition gives the exact identity

    X_(t_j)=Y_(j-1)+I_j.                                   (F6)

For t=t_j+theta Delta with 0<=theta<1, let

    I_(j,t)=int_(t_j)^t [J_s-J_(t_j)] ds.

Then

    X_t=(1-theta)Y_(j-1)+theta Y_j
                         +(1-theta)I_j+I_(j,t).             (F7)

The symmetric stable maximal estimate is

    P(sup_(0<=s<=Delta)|J_s|>eta)<=C Delta eta^(-sigma).

It follows by separating jumps larger than eta and applying the L2
maximal inequality to the compensated smaller jumps; their variance is
`C Delta eta^(2-sigma)`. Evenness gives zero truncation drift. The estimate
is valid in particular for the finite-variation orders used here.

Thus, for each ordinary observation time t in an interval with j>=1,
with exceptional probability at most `2C Delta eta^(-sigma)`, both
the preceding and current interval noises have supremum at most eta.
On this event `|I_j|<=e`, `|I_(j,t)|<=e`, and the final error in F7 is
at most 2e. There is NO union bound over all N intervals: we estimate
ordinary-time occupation and then integrate this uniform per-time bound.

Fix R>=2 temporarily and also restrict to `sup_(t<=1)|V_t^a|<=R`.
Since both forecasts belong to the same lattice, write

    Y_j-Y_(j-1)=n_j L,       n_j in Z.

On the good event, F6 and F4 imply

    |n_j|<= (Delta R+e)/L <=(R+1)/r.

Put `K=ceil((R+1)/r)` and define the deterministic spatial set at time t

    E_a(t)=[-R,R] intersect
          union_(|n|<=K) union_(k in Z)
          {x: |x-L(k+a+theta n)|<=2e}.                      (F8)

Only finitely many k meet the displayed compact. Since X_0=0, the velocity
bound also gives |X_t|<=R. Equations F6--8 show that the actual hybrid
lies in E_a(t) except for the stated bad-noise/velocity events and the
first interval. The time-phase theta is the actual observation phase
within its deterministic mesh interval; calendar time has not been erased.

By F1 and F5, the discarded large-velocity probability is bounded by

    P(sup|V^a|>R)<=C R^(-sigma)+C Delta^(2p-1)/R^2,          (F9)

after harmless constant changes. Thus

    m_a(E_a)>=1-Delta-C Delta^(1-b sigma)
                    -C R^(-sigma)-C Delta^(2p-1)/R^2.       (F10)

## 4. The two deterministic tubes are disjoint at most times

If E_0(t) and E_1/2(t) intersect, for some integers n,n' with
|n|,|n'|<=K one must have

    dist(theta(n-n')-1/2,Z)<=4e/L.                         (F11)

For large N, `4e/L<1/4`, so n=n' is impossible. For any fixed nonzero
integer m, the set of theta in [0,1) satisfying
`dist(m theta-1/2,Z)<=4e/L` has measure exactly `8e/L`.
There are at most 4K possible nonzero m in [-2K,2K]. A union bound gives
a deterministic exceptional set of time phases of measure at most

    32 K e/L <= C_R Delta^(b-2p) ->0.                      (F12)

Let B_N be the corresponding union of observation times across the mesh.
Its total length has this same bound. Every unstopped occupation m_a has
time marginal dt, so m_a(B_N times R)=|B_N|. Outside B_N the two sets
in F8 are disjoint.

Let `A_a={(t,x):t notin B_N, x in E_a(t)}`. They are disjoint and, by
F10--12, each carries mass at least 1-eps_(N,R), where

    eps_(N,R)<=Delta+C Delta^(1-b sigma)+C_R Delta^(b-2p)
                   +C R^(-sigma)+C Delta^(2p-1)/R^2.       (F13)

The common mass `int min(dm_0,dm_1/2)` is therefore at most
`2 eps_(N,R)`: on A_0 use the small m_1/2 mass, and on its complement
use the small m_0 mass. Quadratic overlap is bounded above by that common
mass. First send N to infinity for fixed R, then R to infinity, proving F2.
The total-variation distance of the two probability occupations tends to two.

## 5. Separation from the constant reference itself

For fixed R, the total spacetime Lebesgue measure of E_a is at most

    C_R K e/L <= C_R Delta^(b-2p) ->0.                     (F14)

Indeed each of the at most 2K+1 arithmetic lattices contributes at most
`C(R/L+1)e` length inside [-R,R]. For t>=t_*>0 the reference spatial law
has a bounded density: its characteristic function is

    E exp(i xi X_t^ref)
       =exp[-c_(sigma,lambda)|xi|^sigma t^(1+sigma)/(1+sigma)].

This is an ordinary nondegenerate stable density, with uniform density
bound on t in [t_*,1]. Hence the reference occupation of E_a on that
interval tends to zero by F14. The earlier time interval has mass at most
t_*. Combining this with F10, then taking N->infinity, R->infinity and
t_*->0, proves that each hybrid occupation has total-variation distance
tending to two from its constant reference, despite the exact coupling F1--5.

All stopping variants must retain their own loss. For example, restricting
to a large fixed source compact costs the explicit probability F9. This
does not manufacture a zero-loss statement on a fixed small source domain.

## 6. What this says about the new contact route

VCR35-contact constructs a more restricted family: its resets are genuine
contacts of the SAME native field, and the full original source pays own
deficit, original birth, and reset-feature squares. The construction here
does not establish those premises. It therefore does not refute VCR or its
possible communication consequence using those additional structures.

It does refute a precise shortcut, already at every fixed sigma<1:
small total velocity-reset variance, an exact constant stable reference,
continuous positions, common initial state, and matching physical clocks
do NOT alone imply spatial occupation overlap or spatial total-variation
stability. The two-color laws in F2 provide the direct same-clock failure;
this is stronger than a terminal-only focusing observation.

The exponent ledger identifies what was used: velocity reset cost is
`r^2/Delta`, while the ordinary-time tube count costs `eta/r^2`, and
stable excursions cost `Delta eta^(-sigma)`. All three vanish with F3.
The original source/control of the native field must supply information
beyond those three resources. No theorem or counterexample for the full
classical problem has been inferred from this auxiliary construction.
