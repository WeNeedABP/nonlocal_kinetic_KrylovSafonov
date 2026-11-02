# An untagged Markov replacement preserving the exact profile martingale

Date: 2 November 2026. Author: `/root/physical_response`.
Status: complete auxiliary candidate; independent audit requested.
This is a realization and conditional-future theorem, not kinetic communication
and not a resolution of the unrestricted Holder target.

The exact target remains `../../launch_message.txt`. The motivating inputs are
MRP (`../../sharp_profile_relaxed_martingale_realization_20261027a.md`) and EOS
(`../2026-11-02-window/rank_extreme_occupation_sourced_uniqueness.md`). The proof
below does NOT apply EOS's scalar whole-velocity-graph theorem outside its scope.
Instead it constructs a different compact class in which the EXACT continuous
profile is explicitly a martingale. No differentiability of that profile or
unpaid assertion that it belongs to a smooth generator domain is used.

## EPM1. Precise setting and conclusion

Fix a finite horizon `[0,T]`, dimension `d>=1`, order `0<sigma<2`, and
`0<lambda<=Lambda`. Write `z=(x,v)` and `nu(dw)=|w|^(-d-sigma)dw`.
Choose `0<beta<min(1,sigma)`. Let `U:[0,T] x R^(2d)->R` be continuous and

    |U(t,z)| <= C_U(1+|z|)^a,       0<a<beta/4.             (EPM1.1)

Fix an initial joint law `pi_0(dz,di)` on phase and a finite label space;
for the application the label is `I in {0,1}`. Assume its phase marginal has
a finite beta moment. Suppose there exists at least one actual controlled
kinetic law with this initial joint law, transport `X'=V`, zero symmetric
velocity drift, even predictable row between `lambda nu` and `Lambda nu`,
and such that

    M_t=U(t,Z_t)

is a TRUE square-integrable martingale in the filtration retaining `I` and
the control history. This existence premise is exactly what MRP supplies
after its permitted spatial reflection. It is not deduced here merely from
the viscosity inequalities.

There exists another actual law with the SAME initial joint law and the SAME
function `U` as a true martingale, with all original even stable bounds, having
the following properties.

1. Its actual velocity row is a deterministic Borel function
   `bar k(t,Z_(t-),w)` of untagged physical phase and time, in the occupation
   sense. No initial label is included in this state variable.
2. For every stopping time `tau<=T` and every bounded past variable `H`
   measurable at `tau`, the conditional law of the ENTIRE future phase path
   depends on the enlarged past only through `(tau,Z_tau)`:

       E[H F(tau,Z_[tau,T])]
         =E[H K_(tau,Z_tau)F].                            (EPM1.2)

   Here `K` is the conditional future kernel at that actual sampling rule.
   It is defined on that rule's birth measure; a universal Borel-right family
   from every possible phase point is NOT asserted.
3. The same statement holds after any further enlargement preserving the
   original controlled martingale problem AND the `U` martingale. Independent
   initial randomization and honestly revealed independent source marks are
   examples. Future paths remain untagged phase paths; the permanent label
   stays in the past.

Later marginal curves and source histories may change. All posterior laws,
source marks, and stopping experiments used afterward must be rebuilt from
the selected actual law.

## EPM2. A compact class of genuine profile-martingale laws

Let

    m(dw)=(1 wedge |w|^2)nu(dw),
    K={k in L-infinity(m): lambda<=k<=Lambda, k(w)=k(-w)}.

The weak-star topology makes `K` compact metrizable because `m` is finite
and `L1(m)` is separable. A relaxed control is a measure `eta(dt,dk)` on
`[0,T] x K` whose time marginal is `dt`; this control-measure space is compact.
Use canonical paths `(I,Z,eta)`, with the natural past containing the phase
path and the restriction of the control measure to the elapsed interval.
The predictable density of the control is recovered by left time averages,
as in MRP4. Thus `eta(dt,dk)=dt eta_t(dk)` may be used inside expectations.

For smooth compact phase tests, define

    A^k phi(x,v)=v.grad_x phi(x,v)
       +(1/2)int [phi(x,v+w)+phi(x,v-w)-2phi(x,v)]k(w)nu(dw).

For every such `phi`, this is bounded and jointly continuous in `(z,k)`.
Taylor's theorem near zero and tail integrability prove this directly; no
continuity of a selected feedback field is being assumed.

Let `P_U` be the set of probability laws on these canonical paths for which:

- the initial joint distribution is the FIXED `pi_0`;
- every smooth-test controlled martingale identity holds, with generator
  `int A^k phi eta_t(dk)`;
- `U(t,Z_t)` is explicitly a true martingale in that same filtration.

This is a convex nonempty class. The last condition is a PATH constraint,
not a consequence inferred from a `C2` test identity.

All such laws have the structural estimate

    E sup_(t<=T)|Z_t|^beta <= C(1+E|Z_0|^beta).           (EPM2.1)

Indeed split velocity jumps at one. The compensated small jumps have bounded
quadratic-variation rate, and the large jumps have finite rate and finite
beta moment. Maximal inequalities and `beta<1` give the bound for `V`; the
transport integral gives it for `X`. The same argument gives, uniformly at
stopping times, the usual stable velocity increment bound
`P(|V_(tau+delta)-V_tau|>r)<=C delta r^(-sigma)`, together with the transport
increment control. These imply tightness of `Z` in cadlag path space and
exclude fixed deterministic jumps in any limit.

Take a weakly convergent sequence of these joint laws. The smooth controlled
martingale identities pass to the limit because `A^k phi` is bounded jointly
continuous; a Skorokhod representation gives phase convergence at almost every
time, and every relaxed control has Lebesgue time marginal. Past restrictions
of the control measure have no boundary atom at a deterministic time. A
countable smooth determining core and bounded continuous past cylinders are
enough, followed by a monotone class.

The `U`-martingale identities also pass to the limit. At every deterministic
time, continuity of `U` and absence of fixed phase jumps give convergence in
distribution of the exact values `U(t,Z_t)`. The growth assumption and
(EPM2.1), with `4a<beta`, give uniform fourth moments of their suprema, hence
the uniform integrability needed for the martingale identities and their
square-integrable limits. The initial label remains in all past tests.
Right continuity extends the resulting identities from rational to all times.

This proves that `P_U` is compact. In particular, neither an artificial
saturated bracket budget nor a closed zero-cost graph subclass is required.
The moment and integrability bounds are consequences of the physical row and
the fixed growth of `U`, for every member of the global class.

## EPM3. Select an extreme UNTAGGED occupation point

Map a law `P in P_U` to the pair

    mu_t=Law_P(Z_t),
    xi(dt,dz,dk)=E_P[delta_(Z_t)(dz) eta(dt,dk)].           (EPM3.1)

The label `I` is deliberately omitted from these coordinates. Its initial
joint law is already fixed in `P_U`.

The image `C_U` is compact convex and metrizable, in uniform weak convergence
of the phase curves and weak convergence of finite action occupations. For
compactness of the curves, the smooth core has uniformly Lipschitz expectations
by the bounded generator, and the uniform moment bound supplies tightness.
For continuity of the action coordinate, if `Z_n->Z` in the cadlag topology
and `eta_n->eta` weakly, a bounded continuous test `g(t,z,k)` has
`g(t,Z_n(t),k)->g(t,Z(t),k)` uniformly in `k` at almost every time on the
compact range of a convergent path. The time marginals are `dt`, so its
integrals converge; the remaining countably many phase-jump times have zero
control measure. This proves the needed continuity of the projection.

An extreme point exists without a special external selection theorem.
Choose countably many continuous affine coordinates separating `C_U`.
Successively maximize the first coordinate, then the second on the first
maximizer face, and so on. The resulting nested nonempty compact faces have
a nonempty intersection. Separation makes that intersection a singleton;
an intersection of faces is a face, so the singleton is extreme.

Fix such an extreme point `x=(mu,xi)` and ANY representing law `P in P_U`.
The following argument applies to this actual law. It does not require
preservation of the old row or the old subsequent marginals.

## EPM4. Admissible pasting preserves the exact profile

Fix a stopping time `tau<=T` in the actual filtration and `0<=H<=1` measurable
at `tau`. Write `beta=Law(tau,Z_tau)`. A future segment includes its birth
time and phase, the future phase path, and the restriction of the relaxed
control after birth. This is a standard Borel space. Let

    K_(b,z) = conditional future segment law given (tau,Z_tau)=(b,z),
    K_H(b,z;.) = E[H 1_(future segment in .) | (tau,Z_tau)=(b,z)],
    rho(b,z)=K_H(b,z; whole space)=E[H|tau=b,Z_tau=z].       (EPM4.1)

The kernels `K_H` and `K-K_H` are nonnegative. Conditional optional sampling
of the smooth controlled martingales AND of the exact `U` martingale shows
that each, after normalization when its mass is nonzero, is an admissible
controlled `U`-martingale continuation from `(b,z)`, for beta-almost every
birth point. This follows first on a countable family of future martingale
cylinders and then by disintegration. Crucially their initial profile value
is the SAME deterministic number `U(b,z)`.

For `0<epsilon<=1`, set

    K+ = K + epsilon(K_H-rho K)
       = (1-epsilon rho)K + epsilon K_H,
    K- = K - epsilon(K_H-rho K)
       = (1-epsilon+epsilon rho)K + epsilon(K-K_H).        (EPM4.2)

Both kernels are positive probabilities and admissible continuations. The
displayed positive decompositions are essential: no signed measure is being
declared to be a martingale law.

Keep the ORIGINAL stopped prefix, including its initial label and all past
control records, and attach a fresh future from `K+` or `K-` at its birth
state. The jump causing `tau`, if any, is part of the prefix; future controls
start strictly afterward. Call the resulting laws `P+` and `P-`.
Ordinary conditional pasting proves the controlled test identities across
`tau`: before it use the old law, after it use the conditional continuation.
The same argument proves the `U` martingale across `tau`, because every
continuation starts at `U(tau,Z_tau)`. The fixed initial joint law is unchanged.
Thus `P+` and `P-` belong to `P_U`.

This argument also applies to a further independent/marked enlargement: paste
its original stopped prefix, then project the new law to `(I,Z,eta)`. The
projection is still in `P_U` whenever the enlargement preserved both sets of
original martingales. The label is carried by the prefix, not introduced as
an additional state in the future kernel.

## EPM5. Extremality forces one-time future independence

First paste the unweighted kernel `K` to the original prefixes. This may
change past/future correlations, but it leaves the untagged occupation point
EXACTLY `x`: disintegration at `(tau,Z_tau)` preserves every expected future
phase marginal and every expected future control occupation; before `tau`
the prefix is unchanged.

Consequently the occupation points of `P+` and `P-` have midpoint `x`. Their
difference is twice epsilon times the future occupation difference generated
by `K_H-rho K`. Extremality implies that both points equal `x`. In particular,
for every deterministic `t` and bounded phase test `f`,

    E[H 1_(tau<=t) f(Z_t)]
      =E[rho(tau,Z_tau) 1_(tau<=t) K_(tau,Z_tau)f(Z_t)].   (EPM5.1)

The same conclusion holds for every bounded future action-occupation test.
Replacing `H` by `H psi(tau,Z_tau)` gives the joint assertion with every
bounded birth-metadata test `psi`. Since the kernel expression is itself a
function of that metadata, (EPM5.1) is equivalent to conditional one-time
future independence from the entire past at `tau`.

No deterministic-feedback assumption was needed for this perturbation:
both competing futures are allowed controlled `U`-martingale laws, and their
positive pastings remain in the GLOBAL compact class. This is the difference
from trying to perturb a prescribed Borel forward equation without a
superposition theorem.

## EPM6. Full phase paths and actual stopped sampling

Taking deterministic `tau=s` in EPM5 proves the ordinary Markov property
relative to the full filtration, including `I` and past controls. Use its
conditional transition kernels at a countable family of deterministic times.
For future cylinders `prod_j f_j(Z_(t_j))` with `t_1<...<t_n`, recursively
condition from `t_n` back to `t_1`. Each last conditional expectation is a
function of the current untagged phase. Applying EPM5 at the original `tau`
to the resulting first-time test proves the full cylinder equality on
`{tau<=t_1}`.

For random `tau`, split its birth time among the finitely many intervals
cut out by the `t_j`. Before birth use a separate cemetery symbol; those
values are deterministic from the birth metadata. Apply the same argument
starting with the first observation after birth, and retain arbitrary birth
tests as in EPM5. These cylinders, at rational times together with `T` and
the birth value, determine the Borel future cadlag phase segment. A monotone
class therefore gives (EPM1.2) for every bounded future phase functional.

Conditional transitions need only be defined on their actual marginal/birth
measures. Every weighted intermediate law here is dominated by the original
actual marginal, so no value of an arbitrary version on an unsupported phase
set is used. No claim of continuity or a universal right-process perfection
is hidden in this argument.

## EPM7. The selected control has an untagged Borel feedback version

The action-coordinate part of EPM5 also pays the feedback assertion. For a
bounded continuous `g` on the compact row-action space let

    G_t=int_K g(k) eta_t(dk).

For deterministic `t`, conditional expected future action occupation over
`(t,t+h]`, given the full past at `t`, is a function only of `(t,Z_t)`.
Thus

    A_h(t)=h^(-1) E[int_t^(t+h) G_s ds | F_t]

has a jointly measurable version that is measurable with respect to the
product observation `(t,Z_t)`. On the other hand

    int_0^(T-h) E|A_h(t)-G_t|dt
      <=h^(-1)int_0^h int_0^(T-h)E|G_(t+r)-G_t|dt dr ->0. (EPM7.1)

This is ordinary translation continuity in `L1(dt dP)`; it requires no
samplewise regularity of the control. The predictable version of `G_t` is
`F_t`-measurable. Functions measurable with respect to `(t,Z_t)` form a
closed subspace of this L1 space. Hence `G_t` itself has that measurability.

Use a countable determining family of continuous `g` on `K` and disintegrate
the actual action occupation. It follows that

    eta_t(dk)=bar eta(t,Z_t,dk)   for dt dP-almost every (t,omega).

The barycenter `bar k(t,z)=int k bar eta(t,z,dk)` is a deterministic Borel
row, obeying the original evenness and exact lower/upper bounds. A jointly
measurable representative in `(t,z,w)` follows by the product
Radon--Nikodym construction used in ABR. The controlled generator is linear
in `k`, so this is the actual physical compensator row. At occupation times
`Z_t=Z_(t-)` almost surely; the predictable convention supplies the row in
the jump compensator.

This conclusion is obtained AFTER the phase future-independence argument.
It is not obtained by assuming that a bare conditional average of a rough
row automatically defines a Markov law.

## EPM8. Sharp-profile fidelity survives selection

Suppose now that `I` is binary, `a=alpha`, and `U` has MRP's exact common
same-time modulus and uniform overshoot estimates on `[0,T]`:

    E dist(U(t,Z_t),[0,1]) <= C alpha,
    E dist(U(t,Z_t),[0,1])^2 <= C alpha^2              (EPM8.1)

for every admitted structural law with the fixed initial moment bound.
MRP's pointwise growth/range estimates and (EPM2.1) give precisely this
uniform statement; it is recomputed for the selected law, not inherited
from old marginals. Assume `E|U(0,Z_0)-I|<=D alpha`.

Put `b_t=clip_[0,1] U(t,Z_t)` and `e_t=M_t-b_t`. Martingality with the
initial label in the filtration gives the exact signed expectation identity

    E[(1-I)M_t+I(1-M_t)]
      =E[(1-I)M_0+I(1-M_0)].

Since `|b_t-I|=(1-I)b_t+I(1-b_t)`, (EPM8.1) yields

    sup_t E|b_t-I| <= C alpha,
    sup_t E|M_t-I|^2 <= C alpha,
    E(M_T^2-M_0^2) <= C alpha.                         (EPM8.2)

The exact original `U` and its modulus have never changed. Any live clipping
finite-variation/source estimates can be rebuilt by the same Tanaka argument
as MRP. This selection does not require or imply that old colored marginals,
old source histories, or an arbitrary prescribed coefficient row are kept.

## EPM9. An honest common evolution and finite-time information identities

For the selected law let

    pi_t(z)=E[I|Z_t=z].

This state posterior is NOT a forward martingale. EPM6 does imply that the
two actual labeled marginal laws evolve under one common conditional phase
transition: for `s<t`,

    Law(I=i,Z_t)=Law(I=i,Z_s) P_(s,t).                    (EPM9.1)

Equivalently, if `G_t` is the sigma-field generated by the FUTURE phase path
from `t` through `T`,

    pi_t(Z_t)=E[I|G_t].                                  (EPM9.2)

These future sigma-fields decrease with `t`. Conditional orthogonality gives
the exact finite-time contraction identity

    E pi_s(Z_s)^2-E pi_t(Z_t)^2
       =E|pi_s(Z_s)-pi_t(Z_t)|^2 >=0,       s<t.         (EPM9.3)

The actual-label prediction risk is at most the risk of the clipped exact
profile, so (EPM8.2) bounds it by `C alpha` at every time. Consequently the
entire finite-time reverse-information loss in (EPM9.3) is `O(alpha)`.

No same-time pointwise outgoing carré-du-champ formula for an arbitrary Borel
posterior is inferred here: its source/receiver traces and limiting chain
rule would need their own justification. The finite-time identities are
measure-theoretic and require no phase density or posterior differentiability.

## EPM10. What has been paid and the next obligation

The sharp-profile route can therefore use an actual untagged Markov replacement
that preserves the EXACT continuous original profile martingale and its sharp
near-binary estimates, in every dimension and stable order, conditional only
on MRP's original existence package. This removes a common-evolution ambiguity
from that route; it does not prove overlap or a structural information loss.

The FPR chronological response and all actual observation experiments may be
rebuilt on this selected law. The next concrete obligation is still to turn
the stable lower floor plus kinetic transport into a positive loss or common
part for its two opposite labeled occupations, with all genuine exits/faces.
The finite-time contraction (EPM9.3) supplies an honest comparison framework;
it does not supply that positive gain.

