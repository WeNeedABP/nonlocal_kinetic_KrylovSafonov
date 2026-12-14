# A Bellman patch history with the full original curvature and powered birth sources

Date: 24 November 2026 UTC. Author: `/root/current_transfer`.
Identifier: **BPH38**, version 1.
Status: written constructive auxiliary theorem; independent audit requested.
It upgrades the source-feasibility part of RPH/RPF. It does NOT establish
the inherited native pair-height geometry, the fixed macroscopic cohort
birth, or the complete Gaussian current asymptotics of its evolved law.

## 1. Exact inputs and statement

The construction uses RPH38/RPF38, exact hashes
6cf874c54ccfe8565e95d61bbfd8880388170d3f and
6e9ee5b79c484baa58a6db9da37e1278c12bb038, their independent audit
db6449488fe553e767686b63155ec313ed304172, and CPH38,
`transfer_controlled_patch_hitting_via_proposal_subsets.md`,
b48b983d9b7e14cb3318c50d77a151cad16e30b7. CPH is a written
candidate whose independent audit is requested; the conclusion here
depends on its stated uniform predictable-row probability bounds.
The original source notation is exactly VSL37,
2e9f66627ea66e4c359768e9340fdaa44491b746.

Fix one physical dimension, 0<sigma<2, and an ORIGINAL constant
reference row q_0 in [lambda,Lambda]. Let the desired positive
original source coefficient satisfy

    0<delta<=q_0.                                    (B1)

No different coefficient is silently substituted for delta. The
construction below covers the usual native choice delta<=lambda.
If a separate application prescribes delta>q_0, this argument does
not establish that stronger source margin.

Use the exact normalized kinetic directions l(u) from RSH/CPH and
activity epsilon=C k^(-sigma/2). The interval is either [-theta,0]
for RPH's off-cone history or [-theta,1] through the actual remaining
observer age for RPF. On this whole interval there exist smooth bounded
compactly active underlying features u_0,u_1 such that

    0<=u_i<=1, u_0 u_1=0,
    A_(q_0)u_i>=delta J_(u_i).                       (B2)

Every operator and J uses the full actual stable receiving measure.
For any fixed integer alpha>=2, v_i=u_i^alpha then satisfies the
literal VSL stronger reference inequality

    A_(q_0)v_i>=2delta_v J_(v_i)+2rho_v B_i,
    delta_v=min(delta,lambda)/4, rho_v=lambda/4.      (B3)

Here B_i is the ORIGINAL unweighted convex-power birth, not a
replacement energy. Scalar forcing is zero. The corresponding capped
heights f_i=H(1-u_i) are smooth, lie in [0,H], have max(f_0,f_1)=H,
equal H outside compact sets, and obey A_(q_0)f_i<=-delta J_(f_i).

For the same balanced rare/common/spectator cohort initialization as
RPH/RPF, their total initial own-fidelity defect has the SAME orders

    D_in <= C_N[w epsilon rho^-sigma
                   +epsilon^j rho^2+epsilon^N]+small true tails,
    j=2 on the off-cone past interval, j=1 on the full-age interval.
                                                               (B4)

The radius restriction of CPH must hold. In particular both optimized
radii from RPH/RPF are allowed. Under the actual constant reference
law q_0, the full integrated J_v, B and native energy are O(D_in).

## 2. Auxiliary controls define the fields; they do not receive native budgets

Take the SAME smooth compact terminal function F in [-1,1] used in
RPH/RPF: a rare positive bump, a far positive spectator, a negative
plateau at the common centers, and the true outer cutoff. Put F_0=F,
F_1=-F, with terminal time s=0 or s=1 as appropriate.

On a slightly longer past interval consider all predictable even
auxiliary rows

    q_0-delta<=r(u,h)<=q_0+delta.                    (B5)

The lower endpoint can be zero. These auxiliary rows need not be the
eventual selected law; they are used only to construct deterministic
fields. All fit CPH's fixed upper row bound. On a canonical Poisson
proposal space, allow every predictable acceptance rule in this box,
and define

    U_i(t,z)=inf_r E[F_i(z+X_(t,s)^r)].              (B6)

Controls may depend on the available past. Their set is unchanged by
translating the deterministic initial phase. No existence of an optimal
control is needed for this infimum.

The fields lie in [-1,1]. For any fixed admissible control its expected
payoff has the spatial Lipschitz constant of F. Taking an infimum
preserves that common bound, so U_i are globally spatially Lipschitz.
The uniform displacement estimate in CPH gives time continuity: for
any a in (0,min(1,sigma)), bounded Lipschitz payoffs have variation
at most C_F(epsilon |t-t'|)^(a/sigma) over a short interval. This
bound follows from the uniform stable tail estimate and its a-th
moment, with the harmless bounded-payoff truncation retained.

The constant control q_0 is admissible for both signs. Consequently

    U_0(t,z)<=E_(q_0) F(z+X),
    U_1(t,z)<=-E_(q_0) F(z+X),
    U_0+U_1<=0.                                    (B7)

This inequality is the reason two separate lower envelopes still
produce disjoint positive features. Their optimizers need not agree.

Uniform tightness of all auxiliary increment laws also gives
U_i(t,z)->0 as |z|->infinity, uniformly on the compact time interval.
Indeed |U_i|<=sup_r E|F_i(z+X^r)|, and a compactly supported F can
be seen from a distant initial phase only after a correspondingly
large actual displacement. The full tail bound pays that event.

## 3. Dynamic pasting gives every constant-row supersolution inequality

For every fixed even mark function r(h) in the box (B5), let
P^r_(t,t+h) denote its translation-invariant reference transition.
Then

    U_i(t,z)<=P^r_(t,t+h) U_i(t+h,.)(z).             (B8)

Here is a direct pasting argument. Use r on the first short interval.
Partition phase space into countably many small cells. At the center
of each cell choose one control whose remaining payoff is within
eta of the infimum in (B6); countable choices suffice. At time t+h,
select that continuation using the observed cell, and use the fresh
future proposal noise. This is an admissible predictable concatenation.
The common Lipschitz bound makes its excess continuation payoff at
most eta plus twice the cell diameter times Lip(F), uniformly over
all cells. Let these errors tend to zero to obtain (B8).

Conversely, conditional on the past at t+h, the remaining piece of
any admissible whole control is itself an admissible continuation.
Its conditional payoff is at least U_i(t+h,Z_(t+h)). This and the
uniform displacement bound justify the time continuity used above;
no unproved smooth Bellman solution is assumed.

Multiplying (B8) by a nonnegative smooth compactly supported test,
integrating and taking h down to zero gives, in distributions,

    partial_t U_i+epsilon L_(t,r)U_i>=0
                         for EVERY fixed even r(h) in (B5).   (B9)

The transition is a symmetric convolution. In the test-function
limit its adjoint contributes the same L_(t,r); its L1 difference
quotients are dominated by the full quadratic small-mark/bounded-tail
bound. Thus bounded continuity of U_i is enough. This argument uses
linear inequalities for all r, rather than invoking regularity of a
nonlinear Bellman equation.

## 4. A kinetic group convolution preserves all those inequalities exactly

Write l(t)=l_0+t l_1. The vectors l_0,l_1 form a basis. Let N be the
nilpotent linear map satisfying

    N l_0=l_1, N l_1=0, N^2=0,
    S_s=I+sN.

Then S_(-s)l(t)=l(t-s). For a fixed phase translation a define

    T_(s,a)U(t,z)=U(t-s,S_(-s)(z-a)).                (B10)

Direct substitution in the full receiving integral proves

    (partial_t+epsilon L_(t,r)) T_(s,a)U
       =T_(s,a)(partial_t+epsilon L_(t-s,r))U.       (B11)

The physical mark h and its row r(h) are unchanged. No derivative of
r or new spatial coefficient is introduced. Translations and S_s
have positive Jacobian (det S_s=1), so (B11) also holds for the
distributional inequalities (B9).

Choose a smooth nonnegative unit-mass kernel in (s,a), supported in
s in (eta,2eta) and |a|<eta, and apply the SAME average to U_0,U_1.
Call the results W_0,W_1. Start (B6) on a sufficiently extended past
interval so all arguments are legal. The strictly past time support
also makes W_i smooth in an open neighborhood of the desired final
time, without extending U_i past its terminal data.

Changing variables to the original time and phase shows that W_i
are C-infinity locally in all variables. They stay in [-1,1], retain
uniform decay at spatial infinity, and have W_0+W_1<=0 by (B7).
Every constant-row inequality in (B9) survives the positive average
and is now a pointwise classical inequality.

At any fixed (t,z), take the infimum over all r(h) in (B5). Because
the smooth field has a finite full paired integral, that infimum is
exactly obtained by the sign of its second differences. Therefore

    A_(q_0)W_i>=delta J_(W_i).                      (B12)

In normalized time, J here includes the factor epsilon, just as the
normalized generator does. After returning to original calendar time,
both sides divide by the same normalization factor, so delta is
unchanged. The same convention applies to all subsequent J and B.

## 5. Smooth convex cutoffs retain the original full-J margin

Fix a threshold d_* in (0,1), say 1/4. Choose a smooth convex
nondecreasing scalar function phi on [-1,1] such that

    phi=0 on (-infinity,d_*], phi(1)=1,
    0<=phi<=1, 0<=phi'<=C,
    1-phi(s)<=C(1-s).                               (B13)

For an explicit construction, average (s-d_*-r)_+ against a smooth
unit-mass density supported in a small positive interval of r, and
divide by its value at s=1. Above that small transition it is linear;
the density can be flat at both endpoints, giving a smooth cutoff.

Set u_i=phi(W_i). These fields are smooth and compactly active.
They are disjoint because W_0+W_1<=0 and the threshold is positive.
Let C_phi(z,w) denote the nonnegative scalar convex receiving
remainder with the ACTUAL sending W_i. The exact chain identity and
the triangle inequality give, in the same full paired convention,

    A_(q_0)u_i
       =phi'(W_i)A_(q_0)W_i+q_0 B_phi,
    J_(u_i)<=phi'(W_i)J_(W_i)+B_phi,
    B_phi=int [C_phi(z,+w)+C_phi(z,-w)]dm.           (B14)

Using (B12) and q_0>=delta proves

    A_(q_0)u_i>=delta J_(u_i)+(q_0-delta)B_phi
                                           >=delta J_(u_i).   (B15)

The inequality includes inactive-source incoming births. At an inactive
source the derivative term vanishes but B_phi remains; it has not been
discarded before estimating J. Applying the ORIGINAL VSL power-chain
argument to (B15) proves (B3) with its unchanged B_i and coefficients.
All true far receiving values of u_i and v_i are zero; equivalently
the corresponding capped heights really equal H there.

## 6. The mollification and Bellman infimum preserve the cheap initial budget

CPH's bounds hold for EVERY auxiliary predictable control in (B5).
Thus the worst-case expectation in (B6) is still close to its own
terminal value +1 at each declared initial cohort source:

- at the rare source, the error is C epsilon rho^-sigma;
- at a common source, it is C_N(epsilon^j rho^2+epsilon^N),
  with j=2 off the cone and j=1 in the full-age case;
- at the far spectator and outer cutoff, the same true displacement
  tails used in RPH/RPF apply uniformly over the auxiliary controls.

Choose the kinetic mollifier scale eta after k, rho and the finite
spectator/cutoff distances. Make its source phase shifts smaller than
rho/4 at the rare source and the corresponding core margins at every
other source. Its small past extension preserves the off-cone margin
in the past-only case; alternatively use the fixed slightly larger
past interval in CPH from the outset. All probability estimates are
uniform over these nearby initial phases and times. Averaging them
therefore gives the same bounds for W_i at the ORIGINAL initial
cohort atoms. No error involving a derivative of the native stage
has to be paid; eta can be as small as the fixed construction needs.

The last inequality in (B13), followed by
1-u_i^alpha<=alpha(1-u_i), converts these expected terminal losses
to the native own-fidelity budget (B4). The two cohorts are still the
balanced original labeled measures at those atoms. They now evolve
under the single actual REFERENCE law q_0, not under the different
auxiliary minimizing controls used to define the fields.

The global reference source (B3) and Dynkin yield

    int dt int sum_i [2delta_v J_(v_i)+2rho_v B_i]dmu_t
       <=M-int sum_i v_i(t_0)dmu_(t_0)<=D_in.         (B16)

Also A_(q_0)sum_i v_i^2>=sum_i Gamma_(q_0)(v_i), so

    int dt int sum_i Gamma_(q_0)(v_i)dmu_t<=2D_in.    (B17)

The same reasoning with (B15) bounds the original unpowered J_u
by its corresponding initial own deficit. Thus full curvature and
birth resources, not only quadratic energy, have the cheap history
budget on the same reference law.

## 7. Exponents, actual-law interface, and unresolved native geometry

The CPH radius condition holds whenever rho=k^-gamma, gamma<1/2.
Consequently RPH's optimized past-only choice gives

    D_in=O(k^[-1-sigma^2/(sigma+2)]),

and RPF's full-age choice rho=k^(-1/(sigma+2)) gives

    D_in=O(k^[-1-sigma^2/(2(sigma+2))]),              (B18)

up to the arbitrarily smaller true tails. For 1<h below the respective
exponent, H=k^h gives H D_in->0 and k times every retained reference
resource in (B16)--(B17) tending to zero. The zero scalar forcing may
of course be weakened to the prescribed C/H without invalidating
the reference inequality.

These globally source-feasible, compact classical fields meet the
PROFILE side of the existing WCM/QSL actual-law interface. On any
declared positive observer-age band one may apply that interface to
its OWN regularized raw objective and the original two constraints.
The positive initial own masses and the selected source budget preserve
the required actual positive carrier band. The resulting selected law
is a different law from q_0; its fidelity/curvature/birth estimates come
from its actual selected source inequality, including its chosen small
slack. No reference-prior current formula is transferred to it. This
is an invocation of the existing interface, not a new proof of SLO or
an identification of the selected law's evolved continuous prior.

There remain three material obligations before this construction could
test the FULL native current theorem:

1. **Native pair-height geometry.** The inherited native caps satisfy a
   logarithmic lower bound on f_0(z_0)+f_1(z_1) for opposite active
   points. The localized terminal patch does not automatically satisfy
   it. Near the terminal slice, the constructed fields can approximate
   opposite nearly zero original heights at phase distance comparable
   to rho->0. That conflicts with a fixed logarithmic pair-height lower
   bound unless an additional height/geometry correction is supplied.
   An expected O(log(1/rho)) correction on a rare population might be
   inexpensive, but neither its global source nor its pairwise geometry
   is proved here.
2. **Prescribed macroscopic birth.** The initialized rare/common/spectator
   prior is not the original cohort born at its fixed coarse native
   anchor. The whole history here spans a fixed multiple of the remaining
   observer age; cheap expected entrance defect is not that birth theorem.
3. **Evolved-prior current.** The optimized Gaussian source response and
   complete physical/copy current on the actual continuous selected law
   must be derived. Atomic ZBS asymptotics cannot simply be substituted
   in the joint small-p limit.

The proved upgrade is specifically the globally classical original
positive-J reference inequality and full powered chain births, with
the same cheap localized-history scaling. Those are genuine additional
premises beyond RPH's weaker A_q0v>=0, and they leave the three listed
native/current interfaces open. The unrestricted target remains open.
