# A strict projective log profile gives the d=1 exact estimate by direct contact

Date: 2026-10-29. Author: /root/coupling.
Status: conditional theorem with a written interface reconstruction, awaiting
separate review. The qualifying strict log profile has NOT been constructed at
arbitrary contrast. No unconditional missing regime is claimed.

## Sources and the corrected dependency

SLP: `../2026-10-28-continuation/coupling_pair_strict_log_power_equivalence.md`,
blob c90a4e628e453fbfe728aac2cb78397a47fe6cf8.

PCS: `../2026-10-28-continuation/coupling_pair_shift_synchronous_residual.md`,
blob e11e2f23c4a7406bc63c5767573781c1b118f447.

PSR: `../2026-10-28-continuation/coupling_pair_shift_reflection_remainder.md`,
blob 1d5c6ea32ad41d0d5173dcdcee4ff2e4eb6ff13a.

PPB: `../2026-10-28-continuation/coupling_pair_projective_boundary.md`,
blob e44129e25eb5090f01357bd26a98f51eb68977d6.

DCB: `../../doubled_contact_global_cost_holder_bridge_20261026b.md`,
blob 45774409971e991c66729ac64f786010fd032b95, especially DCB1--6.

SLP correctly does not construct a singular-rate paired process. DCB shows
that such a process is not required for the *classical PDE consequence* of a
global cost: an instantaneous exact-marginal measure at a single nonzero
contact suffices. The one-particle cutoff processes used only for the time
modulus are already supplied by the existing SCI construction. The present
note checks that SLP supplies every global-cost interface of DCB in d=1.

## SDC. Exact conditional statement

Fix d=1, sigma=2s in (0,2) and 0<lambda<=Lambda. Suppose there is a real
periodic C2 function psi on the circle [-1,1] with endpoints identified, and
epsilon>0, such that the PCS or PSR safe log-generator in SLP satisfies:
for every finite ratio z, at least one admitted action has value at most
-epsilon. Synchronous and reflection-only actions may be included exactly as
in SLP; no additional action is used here.

Then the exact estimate in `../../launch_message.txt` holds for this d=1
structural tuple and the saved classical interface: local C1 in (t,x), C2 in
v, compact-continuous derivatives, and bounded measurable exterior velocities.
Its Euclidean exponent can be chosen as

    gamma=alpha/(1+sigma)>0,

where SLP supplies alpha in (0,min(1,sigma)). The constant depends only on
sigma,lambda,Lambda and the fixed chosen profile and margin. In particular,
if a profile and margin are chosen for each structural tuple, this is the
required structural dependence for that tuple. No singular-rate PCS/PSR
process, limiting pair martingale problem, or measurable action selector is
an additional premise of this implication.

## 1. The global cost and its two chart interfaces

Write p=1+sigma and beta=1/p. SLP supplies a positive periodic C2 function
f=exp(alpha psi), with a strict uniform safe power margin. On Y!=0 define

    z=sign(Y) W/|Y|^beta,
    theta=z/(1+|z|^p)^(1/p),
    R=(Y^2+|W|^(2p))^(1/(2p)),
    F(Y,W)=R^alpha f(theta).

Set F(0,W)=|W|^alpha f(1) for W!=0 and F(0,0)=0. The endpoint equality
f(1)=f(-1) makes this continuous. It is positive off the origin.

With rho=|Y|^beta+|W|,

    R <= rho <= 2^(1-1/(2p)) R.

Thus fixed positive multiples of rho^alpha bound F above and below, as
required by DCB1.

For Y!=0 the displayed formula is C1 in Y and C2 in W. At W=0 its required
derivatives are continuous because p>1 and 2p>2. To check Y=0,W!=0, use

    theta=sign(Y)sign(W)
            [1-|Y|/(p|W|^p)+O(Y^2/|W|^(2p))],
    R=|W|[1+O(Y^2/|W|^(2p))].

The matching endpoint derivatives f'(1)=f'(-1) give the same first Y
derivative from both sides:

    F_Y(0,W)=-(f'(1)/p) sign(W)|W|^(alpha-p).           (SDC1)

Differentiating with respect to W up to order two on a neighborhood where
W stays away from zero preserves the expansion, using f in C2; equivalently
differentiate the exact formula before taking Y to zero. Terms involving
theta_W and theta_WW vanish as O(|Y|), while the radial derivatives converge
to those of |W|^alpha. Thus F is C1 in Y and C2 in W away from (0,0), with
the local derivative continuity required by DCB. No regularity at the
receiving origin beyond F(0,0)=0 is required.

## 2. Sign convention and exact original marginals

At a doubled backward contact use the physical coordinates

    Y=x0-x1,       W=v1-v0.

Each backward spatial path has derivative -v_i, so Y'=v1-v0=W. Therefore
the transport term in DCB is exactly +W F_Y, the sign used in SLP/PPB.
Assign the first PCS physical velocity to v1 and the second to v0. Its
difference is W and its exact marginal rows are the two rows required at
the contact. Changing only their labels does not change the class.

For Y>0, a normalized finite target u corresponds to physical difference
u_phys=Y^beta u. PCS's selected channels then have difference destinations
u_phys and 2W-u_phys and finite rates whenever W!=u_phys. If W=u_phys the
selected channels are omitted, as in SLP. The unused common jumps and the
unmatched residual have exactly the original marginals. PSR changes only the
pairing of part of the unused common measure, preserving those marginals.

For Y<0, the physical target is

    u_phys=sign(Y)|Y|^beta u.

Multiplying the difference coordinate and its marks by sign(Y) reduces the
calculation to the same positive-Y chart. Both marginal rows are increment
even, so reflection leaves their structural bounds and the safe estimate
unchanged. The normalized drift has the same sign under this chart change.

At Y=0,W!=0, the bounded-ratio target used by SLP's far-tail argument becomes
u_phys=0. The two selected difference destinations are 0 and 2W, with rate
lambda 2^sigma/(sigma |W|^sigma) each. This is an ordinary finite measure
at the fixed contact. PPB3 and SLP4 supply the exact endpoint power bound;
the small-alpha/large-ratio limits are not interchanged.

All these joint measures are centrally symmetric. The original coordinate
compensator in DCB is

    F_W[ w1 1_(|w1|<=1)-w0 1_(|w0|<=1) ].

Its symmetric truncation vanishes. The difference-compensator conventions
used in PCS/PSR produce the same integral: their discrepancy is odd and
integrable on the relevant separated annuli. In particular reflection uses
difference mark 2w, and the discrepancy between 2w 1_(|2w|<=1) and
2w 1_(|w|<=1) is odd on 1/2<|w|<=1. Selected channels are finite and
paired with their negatives. No hidden drift is introduced.

## 3. The required uniform global inequality

SLP supplies a constant epsilon_alpha>0 such that the constructed safe power
generator is at most

    -epsilon_alpha R^(alpha-sigma)

at every nonzero state. Each actual PCS/PSR joint measure has generator no
larger than that safe expression: its unmatched density is bounded by
(Lambda-lambda)|w|^(-1-sigma), and its optional favorable reflection is
exactly the nonpositive term retained in the safe bound. The exact marginal
coupling construction works for every pair of admissible measurable rows.

Since alpha-sigma<0 and R<=rho, the resulting inequality is

    W F_Y+J_Pi F <= -epsilon_alpha rho^(alpha-sigma).    (SDC2)

This is DCB1, with beta there replaced by alpha. Every integral is absolutely
defined after original coordinate compensation: at the off-diagonal source
local Taylor cancellation is quadratic, while F has tail growth below sigma.
Joint stable marginal bounds pay both estimates. A jump landing at (0,0)
uses its value zero; no receiving derivative is used.

## 4. Direct contact and the time exponent

Apply DCB2--5 to the exact target solution. They first use a separated-tail
velocity cutoff G=chi f and continuous extremal envelopes to repair the
essential-norm issue without assuming the original Borel representative
satisfies pointwise bounds on exceptional bases. The resulting pointwise
selected kernels remain in the original class, so (SDC2) applies to them.

A positive localized maximum of

    G(t,x0,v0)-G(t,x1,v1)-A F(x0-x1,v1-v0)
          -fixed spatial/velocity penalties-fixed backward time penalty

occurs at a nonzero difference. At that one contact choose the instantaneous
Pi above. Its exact marginals and the contact derivative identities give

    0 <= -A epsilon_alpha rho^(alpha-sigma)+C0,
    A a rho^alpha < 2

after normalization. For structural A sufficiently large the two inequalities
are incompatible, since their negative term grows at least as a fixed
multiple of A^(sigma/alpha). This gives the equal-time modulus

    |f(t,x,v)-f(t,y,w)|
       <= C (||f||_infinity+||h||_infinity)
                      (|x-y|^(alpha/p)+|v-w|^alpha).

No pair is evolved through the singular diagonal: one finite-source joint
measure is integrated at one contact. Consequently the divergence of a
selected rate as the source approaches its selected target creates no
existence obligation in this argument.

DCB6 obtains the time modulus using only an actual ONE-particle SCI process
with the kernel replaced by the stable lower baseline below a positive
cutoff eta. Its test error is O(eta^(2-sigma)) for the fixed classical G,
and eta is sent to zero after the comparison. The stable maximal/moment
estimate, its own exit time, and the equal-time modulus give

    |f(t+h,x,v)-f(t,x,v)| <= C h^(alpha/p)

on the target interior after normalization. Thus the Euclidean exponent is
gamma=alpha/p. This is precisely the target conclusion for d=1 under the
strict-profile premise.

## Unresolved premise and scope

The remaining coupling obligation is existence and all-ratio verification of
the strict smooth safe log profile at the desired structural tuple. A sampled
positive margin, a fixed finite target grid, or a finite-mark quadrature does
not establish it. The obstruction notes in this directory require genuinely
changing normalized angular geometry as safe contrast becomes unbounded.

The present bridge removes only the otherwise stated need to construct the
singular-rate *paired* process for this classical direct-contact route. It
does not prove such a process exists, remove the profile premise, or supply
the multidimensional cost needed beyond d=1.
