# Independent audit of the vector quadratic-shear theorem

Date: 3 November 2026. Auditor: `/root/counterexample`.
Audited source: `root_quadratic_shear_profile_holder.md`, frozen
Git blob `b8bea80a8992d579cbac90f4d365eb550851eb49`.
Verdict: **NO_GAP_FOUND in the stated proper-class scope.**

This receipt audits the updated QSH6 source localization. It does
not certify the superseded full-exterior continuity wording in
the earlier blob `0a5e79d164c74cee85de11b82bb3e2dc6f781666`.
The unrestricted kinetic target remains unresolved.

## AQSH1. Independent pushforward and overlap calculation

Put alpha=sigma/2 in (0,1). On each of the 2^d sign orthants,
the map w_j -> z_j=w_j^2 has inverse Jacobian
`2^(-d) product z_j^(-1/2)`. Since `|w|^2=sum z_j`, summing the
sign branches gives exactly

    nu(z)=(sum z_j)^(-(d+sigma)/2) product z_j^(-1/2),
                                                  z_j>0.

The tail in the L1 norm is the original velocity tail outside
`|w|>sqrt(r)`, namely `N(r)=|S^(d-1)|r^(-alpha)/sigma`.
In particular the coordinate-face density singularities are
integrable on every annulus; there is no finite-rate obstruction
after the single radial cutoff `|z|_1>=epsilon`.

For Delta=y1-y0 and rho=|Delta|_1, each |Delta_j|<=rho. Thus on
the proposed reset cube `2rho<=z_j<=3rho`, BOTH z and z+Delta
lie in `[rho,4rho]^d`. Their densities are at least

    (4d)^(-(d+sigma)/2)4^(-d/2)rho^(-d-alpha).

The cube has volume rho^d. The total reset rate is consequently
at least `lambda c_* N(rho)` with precisely QSH's c_*.
The proposed receivers agree: `y0+(z+Delta)=y1+z`.

For the first marginal, translate the reset density by Delta.
Its density at a first-marginal mark w is

    lambda min(nu(w-Delta),nu(w))1_(A_rho)(w-Delta),

which is bounded by lambda nu(w). The second marginal subtraction
is bounded by lambda nu(z) directly. Thus subtraction from either
arbitrary original row in [lambda,Lambda] leaves a nonnegative
Borel residual measure. No receiver symmetry or coordinatewise
ordering of the starting states was used.

## AQSH2. Strict power drift and exact cutoff marginals

For a residual jump z of either marginal, the triangle inequality
gives the QSH upper bound

    [|Delta_after|_1^beta-rho^beta]_+
                 <=(rho+|z|_1)^beta-rho^beta.

Layer-cake integration yields exactly

    I_beta=beta integral_0^infinity
                         (rho+u)^(beta-1)N(u)du.

Split at u=rho. The small part is at most
`beta rho^beta N(rho)/(1-alpha)`; the large part is at most
`beta rho^beta N(rho)/(alpha-beta)`. For beta<=alpha/2 this is
QSH6 with `C_*=1/(1-alpha)+2/alpha`. The two residual marginals
cost at most `2Lambda I_beta`, while the reset gives the negative
term `-lambda c_*rho^beta N(rho)`. The displayed choice QSH8
therefore implies QSH7 with the stated factor 1/2.

The cutoff is compatible with the reset before stopping. If
rho>=eta>epsilon then every reset increment has L1 norm at least
d rho, hence at least epsilon. The original second-marginal
proposal can be lambda nu above epsilon; accepting its reset
density divided by that proposal implements the common channel.
The first-marginal residual uses the translated subtraction just
computed. Separate proposals from Lambda nu implement the exact
two residual measures. Their sum recovers both original cutoff
rows in the joint filtration, including their time and state
dependence. The total dominating rate is finite and fixed at this
epsilon. Co-adapted marginal Dynkin formulas are consequently
legitimate at the COMMON stopping time.

Discarding all negative residual increments gives an upper bound
before truncation, so removing small residual marks introduces no
positive error into the strict cost inequality. The reset remains
present. Capping the cost above the maximum possible pre-stop gap
only decreases its receiving value and therefore also preserves
the upper bound.

## AQSH3. Stopping, actual exits, and order of limits

Inside a fixed comparison box the gap has a structural upper
bound D. Since beta<alpha,

    rho^beta N(rho)>=|S^(d-1)|D^(beta-alpha)/sigma>0.

Apply bounded finite-chain Dynkin to the capped cost until the
first small gap, ambient exit, or elapsed-time cap. Its strict
negative drift gives `E tau<=C rho_initial^beta` uniformly in
epsilon<eta. No moment of the uncapped gap at a large overshoot
is invoked.

A smooth bounded ambient cutoff that vanishes on the starting
box and is at least one on the exit set has generator bounded by
`C Lambda integral min(|z|_1,1)nu(z)dz`. This integral is finite
because alpha<1 at zero and alpha>0 at infinity. Evaluating the
cutoff at the TRUE receiving state makes every ambient exit cost
at least one, even for an arbitrarily distant mark. Applying its
two marginal stopped formulas gives probability at most C E tau.
The elapsed-time failure has probability at most E tau/h0.

For one fixed classical g, the omitted small generator is bounded
on the compact source/receiving neighborhood by

    C Lambda ||grad g||_compact epsilon^(1-alpha).

The derivatives are allowed to depend on g. Subtracting its two
backward formulas incurs the bounded source times E tau, the
actual failure probabilities times its amplitude, and its own
compact continuity modulus at gap eta. The limits are correctly
ordered: first epsilon decreases to zero for fixed g and eta;
then eta decreases to zero. There is no passage to a rough
infinite-activity law and no uniform derivative premise.

## AQSH4. Time modulus and actual kinetic application

The norm of every finite-cutoff marginal displacement is bounded
by the sum of the norms of its Lambda nu proposal marks. Splitting
proposals at u/2 and using the truncated first moment gives
`P(S_h>u)<=min(1,C h u^(-alpha))`. Integrating this tail proves
`E S_h^beta<=C h^(beta/alpha)` for 0<beta<alpha. Applying the
already established spatial estimate at the earlier physical time,
with a slightly larger spatial comparison box, and paying actual
exits by Ch gives the stated time modulus. A fixed intermediate
box supplies the required geometric buffer; its constants are
included in QSH5's fixed-box constants.

For QSH1, the trace `f(t,y,0)` is taken only inside the original
spatial ball. The comparison cutoff has support in the interior
box `(-3a,3a)^d`; it therefore defines a bounded smooth extension
on R^d without inventing original exterior data. At source
y in [-a,a]^d and for |w|<=sqrt(a), the assumed kinetic identity
identifies the ACTUAL receiver with the comparison extension at
`y+w odot w`. The complete mismatch is supported away from w=0.

The audited QSH6 first truncates the TRUE velocity tail to fixed
small marks inside the classical region and pays that tail by
the actual global bound M. Only these inner extremals and the
original material derivative are extended from a.e. to pointwise
using classical continuity and paired Hessian domination. On
v=0, transport vanishes and the retained values agree with the
auxiliary lift. Restoring the auxiliary tail pays another fixed
multiple of Lambda M. Thus the pointwise scalar-vector source is
bounded by H+C Lambda M without choosing values of an essential
h representative on a null fiber or assuming far-exterior
continuity.

At v=0 the paired increments of the auxiliary lift are exactly
the ordinary positive-orthant increments, so its extremal interval
is the one generated by coefficients in [lambda,Lambda]. Projecting
g_t onto this interval and mixing the extremizing rows realizes
an actual Borel row and the stated pointwise source. All integrals
exist by the finite first moment and the fixed individual compact
derivative. The selected row is an auxiliary representation of
this same function, as required by QSH5.

Finally `y=x+v odot v` is uniformly Lipschitz on the asserted final
phase box and stays in `[-a/16,a/8]^d`, inside the scalar-vector
output box. The time exponent beta/alpha is greater than beta.
Composition proves the advertised Euclidean C^beta estimate.

## AQSH5. Scope retained

The result permits arbitrary time dependence, arbitrary dependence
on all d reduced spatial coordinates, arbitrary measurable
original rows, and every fixed ellipticity contrast. Its proof
uses the special velocity-fiber identity QSH1 to move the jump
support into a full-dimensional positive orthant in the REDUCED
variable. Physical velocity-only jumps from distinct arbitrary
positions still have disjoint phase-space supports. This audit
supplies no claim about arbitrary kinetic profiles and no complete
resolution of the saved target.
