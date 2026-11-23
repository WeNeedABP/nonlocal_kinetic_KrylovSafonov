# The capped-price objective has its own bounded-Euler actual source law

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **CPL37**.
Status: proved fixed-stage variational/continuity interface and actual
raw-selector construction for the NEW linear price-cap objective. No
bound for its remaining rough-row current or raw dual multiplier is
asserted.

## 1. Exact sources and unchanged native source constraints

Read PCM37,
`potential_capped_material_price_variational_current_and_endpoints.md`,
exact Git blob `417c2c8b4157595e6605f38bdbcd1c632be91165`, in full.
Use VSL37 version 2,
`potential_powered_cap_source_law_and_chain_birth.md`, exact
`2e9f66627ea66e4c359768e9340fdaa44491b746`, audited at
`a82520906316c53dc24b79808e63cf842ae925ea`; SLO35,
`4ffe43a1adbaaf37816e643bd8aa0240c35c258b`, with its full audit
`21e5fcde59d9c83bca164248e8b13dd51f7f8cb8`; and the bounded-test,
current-time lagged interface of RFL37,
`2f0a36352b2ee34a4eaaac2ff5a16298b63aa257`, audited at
`499dd302c3f638b0bd07a35ee587777856ead0ec`. These law sources and their
matching audits were read in the earlier construction work of this run.
The following argument verifies the new objective-specific hypotheses;
it does not identify any old power or hinge optimizer with this law.

Fix a native classical stage and `v_i=u_i^alpha`, alpha an integer at
least two, with `0<=v_i<=1`, `v_0 v_1=0`, and the same compact active
supports. The actual chosen row must satisfy VSL's full-mark constraint

    A_q v_i>=-F(t)+delta_v J_(v_i)+rho_v B_i^chain,
    F(t)=alpha C_cap/H+eta,
    A_q=Y+L_q, a<=q<=b, q(z,w)=q(z,-w).              (L1)

Keep the same background `a=3lambda/4` and enlarged upper box. The
original strict native reference and the same Slater margin remain
available. At an inactive cap, `J_v=B^chain=L_1v`, so L1 is automatic
for every row in the box because `a>=delta_v+rho_v`. There is still
only one possibly active scalar constraint. Every receiving mark in
J and B remains in L1.

The Gaussian observer is deterministic and strictly positive on the
declared closed positive-age band. Fix `0<p<=1/4`, `m=2/p`, and a
finite cap k>=2. The new objective is

    F_k(v_0,v_1;mu)=sum_i inf_(0<=s_i<=v_i)
       {int P^(1-p)[K(s_i^m mu)]^p+k int(v_i-s_i)dmu},
    P=K mu.                                         (L2)

The source decision s_i is a function of the ORIGINAL source phase.
It is not chosen separately for each Gaussian output or mark, and it
has no independent physical law. The actual row remains tag-blind;
the native phase features and the canonical s_i below determine its
raw coefficient. Immutable-tag comparisons in PCM are not used to
change this objective or its optimizer.

## 2. Existence, uniqueness, and the canonical source representative

For fixed finite nonzero mu, each slot of L2 has a minimizer. One direct
proof uses relaxed measures on `(z,s)`, with marginal mu and
`0<=s<=v_i(z)<=1`. They are tight. Weak limits preserve the closed
constraint and the linear penalty. The colored measure is
`nu(dz)=int s^m dgamma_z(s)mu(dz)`; Gaussian convolution and Holder
give continuity of its power value under these weak limits. In
particular, output tails are controlled by

    int_E P^(1-p)A^p <=[int_E P]^(1-p)[int_E A]^p,    (L3)

so no global output cutoff changes the objective.

Given a relaxed minimizer, replace s by its conditional mean at z.
Jensen decreases the colored measure `E[s^m|z]`, while keeping the
linear penalty unchanged. Monotonicity of the power value therefore
gives a deterministic minimizer. It is unique mu-almost everywhere:
for each output the power term is the square of an `L^m` norm under
the strictly positive Gaussian base posterior. This norm squared is
strictly convex for m>1. Two source features differing on a set of
positive mu measure consequently give strict convexity after output
integration. The linear penalty does not destroy it. A zero slot has
the unique feature s=0 on mu.

For a nonzero optimized slot put

    A=K(s^m mu), R=A/P, B=K(R^(p-1)),
    J=K(R^p), C=s^mB, pi=2s^(m-1)B.                  (L4)

The scalar first-order conditions give the canonical extension to
ALL source phases

    s(z)=min(v(z),(k/(2B(z)))^(p/(2-p))),
    0<=pi<=k, (k-pi)(v-s)=0.                         (L5)

This agrees with the unique minimizer mu-almost everywhere. B is
finite and smooth on source compacts at fixed p: a positive colored
mass in a compact gives a Gaussian lower bound for A, while P is
bounded above by its finite mass times the Gaussian maximum. After
multiplying by the outer Gaussian in B, the remaining quadratic tail
has a strictly positive coefficient proportional to p. This also
justifies differentiating B on compacts.

An actual nonzero native slot has a nonzero optimized slot. Indeed,
testing a small multiple `s=t v` gives a quadratic power cost and a
strictly linear improvement of the penalty from s=0. Thus s=0 cannot
minimize if `int v dmu>0`.

## 3. The exact bounded raw Euler test and zero-slot continuation

PCM's envelope calculation gives the original-mu Euler test

    Psi_i=(1-p)J_i+p C_i+k(v_i-s_i),
    Psi=sum_i Psi_i.                                (L6)

It obeys globally

    0<=Psi_i<=1+k v_i, 0<=Psi<=2+k,                  (L7)

because `pC_i=(p/2)pi_i s_i` and L5 imply
`pC_i+k(v_i-s_i)<=k v_i`. These are bounds on the WHOLE matched
envelope. The isolated term pC_i can have a downward derivative
corner at clipping and is not assigned its own full stable generator.

For clarity, the scalar part in L6 has the exact form

    H_p(B,v)=min_(0<=s<=v)[pB s^m+k(v-s)].             (L8)

If `a_B=(k/(2B))^(p/(2-p))`, it is `pB v^m` for v<=a_B and
`k v-k(1-p/2)a_B` for v>=a_B. Its first derivatives with respect
to B and v match at the interface. Hence it is a C1 matched
envelope with locally bounded second derivatives in its positive
smooth arguments. Composed with the fixed native fields and Gaussian
B, the full Psi has the physical `C^(1,1)` regularity needed for a
paired stable test at a fixed positive stage. Its base J is globally
bounded and smooth; its scalar source part vanishes off the fixed
native support. Only physical second derivatives are needed.

If a trial prior has zero colored slot, take s=0 and use the canonical
raw continuation

    Psi_i(z)=k v_i(z).                               (L9)

This is the actual one-sided mu derivative, not a fictitious positive
colored density. To check it, add a small mass epsilon on a compact
where v>0. A positive base Gaussian band gives a power cost bounded
below by `c epsilon^p ||s||_m^2`, whereas the linear improvement of
the penalty is at most `k epsilon ||s||_1`. Minimizing this scalar
competition saves at most `C epsilon^(2-p)=o(epsilon)`. The first
variation is therefore exactly `k int v d(delta mu)`. Removal of
mass where v=0 contributes zero to this slot. The same conclusion
follows as a nonzero slot tends to zero: B tends locally to infinity,
s tends to zero, J tends to zero, and the matched raw envelope tends
to k v.

At a zero slot the material derivative on the actual mu support is
zero, since v=0 there. L9 concerns changes of the source measure that
can introduce a new active phase. It does not assign a nonzero
material price to an inactive sending cap.

## 4. Weak-prior and time continuity required by the actual selector

Let mu_n converge weakly with fixed mass on a tight family, and let
the fixed-stage native features and positive Gaussian parameters
converge on their declared compact bands. The relaxed-measure proof
above gives lower continuity of the optimized value. For the upper
bound approximate the old minimizer in `L^m(mu)` by continuous compact
source functions, clamped between zero and v. Lusin approximation
followed by the usual bounded continuous approximation suffices.
The power value is continuous in this approximation: Minkowski for
the output `L^2` norm of conditional `L^m` norms, together with L3,
bounds its difference by a quantity tending to zero with the source
`L^m` difference. A fixed continuous recovery feature can then be
evaluated on mu_n. This proves value continuity.

Uniqueness forces every weak limit of optimal relaxed measures to
equal the graph of the old optimizer. Consequently their colored
measures converge weakly, and A_n and P_n converge locally uniformly.
If the limiting colored mass is positive, the preceding Gaussian
lower bounds give a common integrable bound in the negative-power
backprojection on source compacts. Thus B_n and the canonical
matched raw tests converge locally uniformly. If the colored mass
vanishes, B_n tends uniformly to infinity on compacts and the raw
tests converge instead to L9. Their global bound L7 then handles
all weak occupation integrals by ordinary tightness.

This proves the specific joint-weak continuity needed for the
finite-annulus raw selector. Current-time native features are used
when evaluating the objective on lagged marginals; the constraint
field is not shifted back to an earlier calendar time. Its continuity
follows from the same argument, because the native fields have the
fixed classical time/phase regularity.

On an actual two-cohort positive band, optimized colored masses also
have a direct positive lower bound at fixed p. Normalize total mass
to M and write the true cohort mass fractions as w_i>=w_*>0. Choose
the native parameters so that each own mean feature is at least 3/4,
as supplied by L1 and its honest entrance defect. If
`k>=2/w_*` (k=4 for equal half masses), then

    int v_i dmu>=3M w_*/4,
    k int(v_i-s_i)dmu<=N_p(v_i)<=M,
    int s_i dmu>=M w_*/4,
    int s_i^m dmu>=M(w_*/4)^m>0.                    (L10)

This bound uses the actual new source law and its true cohorts.
The same current-time positive band holds for sufficiently fine
lagged marginals. Before both cohorts are present one may use the
original feasible reference, or the bounded zero-slot continuation;
no nonexistent earlier colored mass or fictitious common entrance
is introduced.

## 5. The actual raw law for the capped objective

Fix p,k, the native stage, an honest scalar source slack eta, and a
finite symmetric controlled annulus E. At a trial marginal compute
the ORIGINAL canonical capped test L6, then maximize

    int_E r(z,w) delta_w^2 Psi(z)dm(w)

over the SAME box and actual scalar native source constraint L1.
The inactive constraint remains automatic as in Section 1. The
strict reference and its full J/B margin give the original Slater
condition. The raw coefficient is bounded on E, predictable through
the lagged construction, and jointly weakly continuous by Section 4.
Therefore SLO's compact relaxed-control construction and its actual
martingale/occupation passage apply with this new bounded Euler
family. They produce a common, tag-blind, source-feasible law whose
row is an actual raw optimizer of L2 on E.

The usual sequence removes the current-time lag and optimization
tolerance, then takes the legal annular/source-approximation limits
with their actual errors. The native constraint and its full tails
remain L1 throughout. Raw tests are the matched envelopes L6-L8;
one does not pass an isolated divergent generator of the clipped s
or of pC. On actual positive bands L10 gives the ordinary Gaussian
backprojection domination needed for the combined full-current
identities. Alternatively the full current can first be kept on
common annuli and passed with its nonnegative receiving pieces as
in PCM. No prior or receiving field is refitted during that passage.

The source and baseline ledgers depend only on L1, not on the old
objective. Hence VSL's own-height, full J/B, fixed native baseline
and pooled action estimates hold on THIS newly constructed law.
In particular a bounded native material price can honestly multiply
the pooled action: `int pi_i T_i<=k int T_i` for every nonnegative
native source test. This is the sender estimate that the previous
unbounded-price law lacked.

## 6. Current and endpoint clauses that are retained, not re-proved

PCM's exact receiving identity applies to this law:

    P_cap=P_power,s+(k-pi)delta(v-s)>=P_power,s

for each oriented true receiver. Its full constant physical floor
therefore retains BRH. The material derivative is `int pi Yv`, with
0<=pi<=k, and the deterministic Gaussian covariance derivative is
the original optimized power Fisher evaluated at the OLD s. The
source envelope theorem cancels the variation of s; it does not
introduce an additional covariance copy. Uniqueness, the fixed-stage
continuity and L10 justify that envelope passage on the actual
positive band. At zero slots the bounded continuation has the
corresponding one-sided current interpretation.

The native endpoint conclusions are exactly PCM's: the original
baseline `int(v_0^2+v_1^2)` lies below the capped value, the capped
gap is at most the original N_p(v) gap, and the literal balanced
two-atom coarse entrance is unchanged for k>=4. The same native
fields and actual new-law height ledger are used. The optional
K-Lipschitz comparison with immutable labels is an endpoint/value
comparison; a label-optimized row has not been substituted for L6.

Bounded material price does NOT by itself bound the original raw
dual multiplier lambda. Nearly flat native curvature can still
make a raw source ratio large. This note proves the actual-law
interface and the availability of bounded-price native ledgers;
the remaining rough posterior covariance, signed raw capacity,
and complete positive-current estimate require their own argument.
