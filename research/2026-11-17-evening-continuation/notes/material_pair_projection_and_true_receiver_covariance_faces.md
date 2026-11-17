# Same-time pair projections and true-receiver covariance faces

Date: 2026-11-17 UTC. Author: `/root/material_time`.
Identifier: **PPC28**, version 2.
Status: complete auxiliary candidate; independent audit requested.
The exact kinetic Holder target remains unresolved.

This note applies the inherited terminal projection theorem to literal
independent pairs, and separates an even simpler receiver-versus-ordinary
product estimate. Its new use is an explicit positive-power bound at ALL
rank-deficient covariance faces of a determinant-normalized Gaussian pair
overlap. The true receiver may have atoms in time and arbitrary overshoots.
The result does not bound a posterior denominator or a receiving refit, and
normalizing the Gaussian kernel changes its covariance current.

## 1. Existing original laws and the precise inherited input

Let `(X^j_t,V^j_t)`, `j=0,1`, be independent existing conservative kinetic
semimartingales on `[0,H]`, with `X^j_t=X^j_0+int_0^t V^j_s ds`, no
continuous velocity martingale, and zero canonical drift under symmetric
truncation. Their predictable original increment rows satisfy

    q^j_t(w)=q^j_t(-w),  lambda<=q^j_t(w)<=Lambda,
    nu_D(dw)=|w|^(-D-sigma)dw,  0<sigma<2.                (PPC1)

Arbitrary retained histories and initial laws are allowed. Independence
means independence of the complete two path laws, conditional on any
explicitly retained common initial record. It does not mean that future
increments of either path are independent of that path's past. The
conditional versions below require the stated characteristics in each
record fiber, and then use positive mixing with the original record law.

The inherited PTC theorem is
`research/2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`, Sections PTC1--PTC5.
Its matching written audit is
`source_power_terminal_projection_concentration_audit.md` in the same
directory. Both were read completely. PTC gives, for one actual law,

    sup_z P(|a.X_t+b.V_t-z|<=r)
       <=min(1,C[r/A_t(a,b)^(1/sigma)]^beta),
    A_t(a,b)=int_0^t |b+(t-s)a|^sigma ds,                (PPC2)

with structural `C,beta>0`, without an initial moment, initial density,
Markov selection or coefficient-regularity hypothesis. The estimate also
holds conditionally after an available stopping or deterministic base time.
The scalar projection is obtained by the exact focal martingale
`a.X_s+[b+(t-s)a].V_s` and its deterministic operational clock. A single
zero of the affine coefficient has zero clock measure.

## 2. The complete difference law is still an original even law

Set

    Z_t=X^0_t-X^1_t,   W_t=V^0_t-V^1_t.

In the joint product filtration, simultaneous jumps of the two velocities
have probability zero. Indeed each path has countably many jumps, and
each deterministic time has zero jump probability because its compensator
is absolutely continuous in time; independence and conditioning on the
countable jump set of the other path prove the assertion. This reasoning
does not count the infinitely many small marks as a finite-rate process.

The velocity difference has the actual predictable increment row

    q^Delta_t(w)=q^0_t(w)+q^1_t(-w),
    2lambda<=q^Delta_t(w)<=2Lambda,
    q^Delta_t(w)=q^Delta_t(-w).                          (PPC3)

Both canonical drifts remain zero, all physical marks remain, and
`Z_t=Z_0+int_0^t W_s ds`. Thus PTC applies directly to the difference law.
Let `ell=(a,b)` be any Euclidean unit vector of `R^(2D)` and write
`D_t=(Z_t,W_t)`. For every fixed `h_*>0`,

    sup_(t in [h_*,H], |ell|=1, z in R)
          P(|ell.D_t-z|<=r) <= min(1,C_* r^beta_*),
                                                    0<r<=1. (PPC4)

Here `beta_*` is the PTC exponent for `(D,sigma,2lambda,2Lambda)`;
it need not be identified with an exponent from a different theorem.
Uniformity follows because `A_t(a,b)` has a positive minimum on the
compact set `t in [h_*,H], |(a,b)|=1`. It cannot vanish there: an affine
vector `b+(t-s)a` vanishing for almost all s would force `a=b=0`.

For every `0<gamma<beta_*`, layer cake gives

    sup_(t,ell,z) E min(1,|ell.D_t-z|)^(-gamma)
                                           <= C_(gamma,h_*,H). (PPC5)

The integrand is infinite at zero. Its finite expectation in particular
proves that every displayed scalar projection has no atom. No phase
density or supercritical-dimensional energy follows from this bound.

### A bounded physical-time average needs no positive-age buffer

For `0<t<=H` and `|(a,b)|=1`, finite-dimensional norm equivalence gives

    A_t(a,b)=t int_0^1|b+t u a|^sigma du
       >=c_sigma t (|b|^2+t^2|a|^2)^(sigma/2)
       >=c_(sigma,H) t^(1+sigma).                  (PPC5a)

The first lower bound follows by continuity and positivity of
`int_0^1|B+u A|^sigma du` on `|(A,B)|=1`; its only zero would require
A=B=0. The second uses `t<=H` and the unit normalization. Shrink the
PTC exponent, if necessary, to a positive beta_bar with

    beta_bar<=beta_*,   kappa=beta_bar(1+sigma)/sigma<1.

Since `min(1,C x^beta_*)<=C' x^beta_bar`, PPC2--PPC3 imply

    P(|ell.D_t-z|<=r)<=C_H r^beta_bar t^(-kappa).

Therefore every bounded nonnegative time weight eta satisfies

    sup_(|ell|=1,z) int_0^H eta(t)
                     P(|ell.D_t-z|<=r)dt
                       <=C_H ||eta||_infinity r^beta_bar. (PPC5b)

There is no derivative of eta and no initial moment in this terminal
concentration consequence. The stronger BV/Besov conclusion in Section 3
still needs its own fixed C1 weight and moment hypotheses. Arbitrary
initial birth mixtures retain PPC5b by integrating each original source
at its elapsed age; the constants are uniform in the initial phase.
A singular or time-atomic RECEIVING age measure does not receive this
upgrade unless its displayed `age^(-kappa)` integral is separately paid.
The same proof permits deterministic time-dependent unit directions and
centers, because the terminal bound is uniform before time integration.

An immutable initial pair-color restriction may be inserted into every
expectation in PPC4--PPC5 by domination. So may the actual alive indicator
`1_(t<tau_0 wedge tau_1)`, where the tau_j are true stopping times. These
are UNNORMALIZED submeasure bounds. Normalizing an arbitrary retained
restriction divides this bound by its actual mass. For a genuinely INITIAL
immutable color, however, there is a stronger separate argument: condition
on that initial color BEFORE applying PTC. This changes only the initial
law; its future predictable row still satisfies PPC1. The normalized
initial-color law therefore has the SAME structural constants, with no
rare-color penalty. The same applies in each declared initial-record fiber.
No such argument is supplied for survival or future-selected restrictions.
PTC does not apply automatically to the distribution at the random exit
time itself.

## 3. Time-averaged spatial pairs also retain the whole PAV estimate

Suppose the initial velocities have the moment required by PAV27, take
`tau=tau_0 wedge tau_1`, and let eta be one fixed nonnegative C1 time weight.
For a unit spatial e and fixed bounded c, the actual measure

    m(A)=E int_0^tau eta(t) J
                      1_(e.Z_t-ct in A) dt              (PPC6)

uses the SAME physical time in the two copies. `J` is any immutable
initial pair-color indicator. Apply PAV to PPC3, not to independently
time-averaged one-color marginals. Its off-resonant BV decomposition and
its slab estimate give

    ||T_h m-m||_TV <= C |h|^eta_*,
    eta_*=beta_Delta/(1+sigma+beta_Delta)>0,             (PPC7)

and a density in every `Lp`, `1<=p<1/(1-eta_*)`. All initial and true
stopped endpoint terms from PAV remain. This statement permits arbitrarily
young times because its terminal faces and initial moment are paid; the
fixed-positive-age terminal bound PPC4 requires no such moment.

There is also the endpoint interval estimate

    sup_a m([a-r,a+r]) <= C r^eta_*,   0<r<=1.         (PPC8)

To see it directly, the PAV off-resonant density has total variation
`C delta^(-1-sigma)` and finite mass, hence essential supremum at most
that variation. Its omitted positive slab has mass `C delta^beta_Delta`.
An interval of length 2r therefore costs
`C[delta^beta_Delta+r delta^(-1-sigma)]`; optimize delta as in PAV.
This avoids asserting an unproved endpoint Lp embedding.

Source: PAV27,
`research/2026-11-17-morning-continuation/notes/root_one_projection_time_average_besov_density.md`,
blob `8d61813e51b9604f6cf0a98c1229359ad5436f00`, with matching audit
`audits/joint_current_audit_one_projection_time_average_besov.md`, blob
`5b54b1aaa30dd2ab148c5cb643dfee8bf50b6595`.

## 4. Product-born natural laws: the actual one-sided transfer

For an ACTUAL conservative Gaussian natural law with
`g(v)=exp(-a|v|^2)` and genuine product receiver `eta=g^2/Z2`, GLG27 gives
an equivalent original law with receiver `r=g/Z1` on the same paths, and

    dP^g/dP^o | F_t
      =g(V_t)/A exp(-int_0^t H_s ds),
    A=Z2/Z1,   H_s=(L_q g)(V_(s-))/g(V_(s-))>=-C_g.   (PPC9)

Consequently, for all nonnegative path tests through H,

    E^g F <= C_(g,H) E^o F,
    C_(g,H)=exp(C_g H)||g||_infinity/A.                (PPC10)

The product-start tilt preserves each original incoming spatial/color/
history record because the fresh receiver remains mixed. On two independent
copies the product domination constant is `C_(g,H)^2`. Therefore the positive-test estimates PPC4--PPC6 and PPC8 transfer to
these ACTUAL natural pairs with that constant, at the scopes and initial
moments already displayed. The PAV density consequence also transfers:
if `m^g<=C m^o=C rho^o dy`, then `m^g=rho^g dy` with
`0<=rho^g<=C rho^o`, so every displayed Lp bound is preserved. The TV
translation/Besov estimate PPC7 and its strong L1 compactness consequence
do NOT follow from this domination: a bounded rough density multiplier
need not preserve a translation rate. No such natural-law transfer is
claimed here. This is an upper bound on positive
quantities under the natural law; it is not an upper bound for the inverse
likelihood and does not transfer a native prelimit fidelity budget in the
opposite direction.

The same transfer holds for any other specified product ground with bounded
g and a structural lower bound for H. GLG is not an existence theorem for
an otherwise unspecified natural law.

Source: `research/2026-11-17-morning-continuation/notes/root_localized_reciprocal_ground_change_and_gaussian_path_tails.md`,
GLG27 Sections 5--7, blob `6b1c9bd46e05b4bc651b473158e90b86c73b57b8`.
Only its exact actual-law identity and one-sided inequality are used.

Original births at different physical times can be retained by conditioning
on their already declared initial records, starting the pair at the later
birth, and then using a uniform positive elapsed age after that later birth.
The bounds are uniform in both initial phase states, so positive mixing
uses the unchanged source weights. No future-dependent source selection,
new revealed receiver velocity, or undeclared recent-age renewal is allowed.

## 5. An arbitrary true receiver against an independent ordinary copy

This application does not need a second diffuse receiving law. Let mu_t be
one finite ordinary submeasure satisfying the terminal slab bound

    mu_t{|ell.z-a|<=r} <= C r^beta,
    t in J,  |ell|=1,  a in R, 0<r<=1,               (PPC11)

with total mass bounded uniformly. A full original law at age at least
h_* satisfies this, and Sections 2 and 4 identify admitted color and
natural-law restrictions. Let R(dt,dz) be ANY finite positive measure
on J times phase space. In particular it may be a literal true exit/
receiving measure, may have time atoms, and may charge unbounded overshoots.

Form exactly the bilinear measure

    R(dt,dz) mu_t(dz').                              (PPC12)

Then, uniformly in the unit ell,

    int 1_(|ell.(z-z')|<=r) R(dt,dz)mu_t(dz')
                                    <= C r^beta R(total), (PPC13)

and for every `0<gamma<beta`,

    int min(1,|ell.(z-z')|)^(-gamma) R(dt,dz)mu_t(dz')
                                    <= C_gamma R(total). (PPC14)

Proof: at each actual receiver `(t,z)`, use `ell.z` as the deterministic
center in PPC11, then integrate the positive inequality against R. The
bound is uniform at EVERY deterministic time in J, so a time-atomic R
causes no exceptional-time issue. The statement does not require R to
have a density or to satisfy PTC at its own stopping time.

PPC12 is essential. An independent ordinary copy may be introduced to
realize that product, but a same-path receiver/ordinary correlation cannot
be replaced by the product without an exact identity or inequality. If a
posterior refit involves `1/P_t(y)`, or a normalized rare color, that factor
has not been paid. The total R mass on the right is literal, not assumed
small or finite without a separate native estimate.

## 6. Every rank-deficient covariance face of a normalized pair overlap

Let n=2D and let C be a positive definite n-by-n covariance matrix. For
either an ordinary independent pair law at one admitted positive-age time,
a bounded physical-time average supplied by PPC5b (with beta_bar), or the
receiver-ordinary bilinear measure in Section 5, write dM for the resulting finite difference measure in `d=z-z'`.
Assume its mass is at most M0 and its every-unit-projection small-ball
constant is at most K0, as supplied above. Define

    Q_C(d)=d^T C^(-1)d/8,
    U(C)=int exp(-Q_C(d)) dM(d).                     (PPC15)

If `lambda_min(C)=epsilon^2<=1`, choose a corresponding unit eigenvector
e. Then `Q_C(d)>=(e.d)^2/(8epsilon^2)`. Layer cake for the Gaussian and
the uniform projection small-ball estimate give

    0<=U(C)<=C_(beta)(K0+M0) epsilon^beta.          (PPC16)

For example, split `|e.d|<=epsilon` and the annuli
`2^j epsilon<|e.d|<=2^(j+1)epsilon`; the resulting series is bounded by
`C K0 epsilon^beta sum_j 2^(j beta) exp(-4^j/8)`, with the remaining
large-radii part bounded by the same power times M0. Uniformity in e is
why the eigenvectors may rotate and ANY covariance rank may collapse.

For each fixed nonnegative integer k,

    int (1+Q_C(d))^k exp(-Q_C(d)) dM(d)
                              <=C_k(K0+M0)epsilon^beta. (PPC17)

Absorb the polynomial into `C_k exp(-Q_C/2)` and repeat PPC16. In
particular logarithmically normalized covariance derivatives are also
small. With the symmetric-matrix pairing convention,

    D_C U[H]
      =int exp(-Q_C) d^T C^(-1)H C^(-1)d/8 dM,

so for `|C^(-1/2)H C^(-1/2)|<=1`,

    |D_C U[H]| <=C(K0+M0)epsilon^beta.              (PPC18)

Differentiation is justified first in a compact positive-definite
covariance neighborhood; each derivative is a polynomial times a
Gaussian and hence bounded uniformly in d there. Fixed higher normalized
derivatives follow in the same way, with constants depending on order.

For Gaussian observations with density
`k_C(y)=(4pi)^(-n/2)det(C)^(-1/2)exp(-y^T C^(-1)y/4)`,
the exact bilinear overlap is

    int (k_C*mu_0)(y)(k_C*mu_1)(y)dy
       =(8pi)^(-n/2)det(C)^(-1/2) U(C).             (PPC19)

Thus PPC16 pays a boundary for the DETERMINANT-NORMALIZED overlap U.
It does NOT show that the unnormalized overlap in PPC19 vanishes: its
determinant factor may exceed this small power. Likewise differentiating
U instead of the overlap changes the full current by
`(1/2)tr(C^(-1)C')U` along a covariance path. That dimensional clock is
not omitted. A successful covariance argument must retain it and connect
its selected functional to the actual original-color decoder deficit.

### Initial-color refinement of the normalized pair face

For two genuine immutable initial colors (or two separately declared
initial-color laws), condition at birth as in Section 2. Let their masses
be pi_0,pi_1, with pi_0+pi_1=1, and let P_i=k_C*mu_i. The normalized law
of each nonzero color satisfies PPC4 with constants independent of pi_i.
For every output y, the same one-dimensional Gaussian layer cake gives

    P_i(y)<=C pi_i det(C)^(-1/2) epsilon^beta,
    P_0(y)+P_1(y)<=C det(C)^(-1/2) epsilon^beta.       (PPC20)

The factors `(4pi)^(-n/2)` are absorbed in C. To check this directly,
project onto a minimum-eigenvalue eigenvector e, drop the other
nonnegative terms in the Gaussian exponent, and use the slab estimate
with center e.y. The bound is uniform in that center and in e.

Writing the raw Brier risk as

    B(C)=int P_0 P_1/(P_0+P_1)dy,

PPC20 and PPC19 imply the stronger boundary comparison

    U(C)<=C epsilon^beta B(C).                       (PPC21)

Indeed `int P_0P_1<=||P_0+P_1||_infinity B(C)`, and multiplication by
the exact determinant factor in PPC19 proves PPC21. This estimate uses
the original initial colors, not a posterior relabeling. Generic
survival or future selection retains its explicit normalization costs;
PPC20 does not assert a uniform bound for a reconditioned selected law.
The determinant/current warning following PPC19 is unchanged.

## 7. Remaining mathematical obligations

The bounds in this note give a complete positive test at covariance
collapse and a receiving product estimate with the true receiver intact.
They do not prove joint phase density, time-position density, normal-trace
absolute continuity, or communication of two Borel segregated colors.
PAV's whole-frequency spatial density is still time averaged. PTC's
fixed-time conclusion is only a small positive concentration power.

The next executable test is to derive an EXACT original-color receiving or
covariance current whose boundary is U or a quantity controlled by PPC16,
while keeping the determinant derivative, native source weights, all
posterior denominators and all original physical marks. The receiver
corollary can be applied only if the needed bilinear product is the actual
one in that identity. Those bridges remain open.

Fixed new research window: 2026-11-17 20:39:15 UTC to
2026-11-18 04:39:15 UTC. Earlier source-window times are historical.

Version 2 preserves version 1 exactly and corrects the one-sided ground
transfer after receiving_exit review: only positive estimates and Lp
domination transfer, not TV/Besov translation regularity. It also records
the independent initial-color conditioning argument and PPC20--PPC21.
Receiving_exit also identified PPC5a--PPC5b: after shrinking the exponent,
bounded ordinary time averages need no positive-age buffer, whereas
arbitrary true receiving age measures keep their explicit age singularity.
