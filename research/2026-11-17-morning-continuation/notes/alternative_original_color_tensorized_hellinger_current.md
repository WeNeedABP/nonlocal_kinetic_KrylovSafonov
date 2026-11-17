# Independent original-color copies and a tensorized Hellinger current

Date: 2026-11-17 UTC. Author: `/root/alternative_route`.
Identifier: **TCH27**, version 2.
Status: exact replicated-law construction, factorized all-mark/current
ledger, and native width/fine estimates. Independent audit requested.
The remaining covariance/physical-time closure is not claimed.

The HSC/MHD full-score current uses an affinity H<=sqrt(B), while the
native full-phase layer cake directly controls B. Squaring H in one
already identified covariance creates an extra product derivative. A
different construction keeps independent actual copies and independent
covariance coordinates. Their original-color affinity is a PRODUCT, and
the block covariance divergence has no such extra derivative. This
prices the pure label variation and fixed Gaussian logarithmic losses
by the native B budget. The critical physical clock still sums over
the copies and is not defeated by taking a power.

## 1. Actual copies, initial color restriction, and unnormalized mass

Start with ONE existing conservative original kinetic law, with its
immutable original bit I and actual increment-even row q. The row can
retain the original predictable history. Write the finite colored
path laws as P_i, with masses pi_i=P(I=i), i=0,1, and pi_0+pi_1<=1.
The SFF application uses the full continued original q_s law, not an
additional gray-killed law and not a projected natural process.

Take k independent copies of this actual law and restrict their joint
measure to the INITIAL event

    E_same={I_1=...=I_k}.

Do not normalize. On the retained event set I=I_1. The two colored path
measures are exactly

    P_i^(k)=P_i^tensor k,    mass(P_i^(k))=pi_i^k.           (TCH1)

The event is measurable at the initial time. Thus every original
martingale equation, compensator, true receiving value, and exit
overshoot remains valid under the restricted finite measure. The
generator is the SUM of the k actual block generators. It is not an
isotropic stable generator in the enlarged velocity dimension: its
jumps occur in coordinate blocks. No theorem for the enlarged target
class is being invoked.

If one chooses a probability normalization, it is the single fixed
division by `pi_0^k+pi_1^k`; its dependence on the original color masses
must be kept. All formulas below use the unnormalized convention.

For any nonnegative one-copy quantity E_j and retained color i,

    E_(P_i^tensor k)[E_j]=pi_i^(k-1) E_(P_i)[E_j].          (TCH2)

Consequently original error, harmonic-work, counted-receiver and true
exit estimates transfer by their actual factors pi_i^(k-1), and sums
over copies cost at most k times the original bound. There is no
Holder exponent loss, conditioning on future survival, extra Campbell
factor, or relabeling at later marks.

### Original birth records

For a disintegrated source one may apply this construction on each
original birth fiber S, then integrate with the SAME declared outer
weight M(dS). All copies on that fiber have the same original birth
time, physical time S+r, and their own actual continuation/counts.
The fiber masses are pi_i(S)^k. This is a replicated diagnostic of
the original source; it is NOT asserted to be a new one-path incoming
source with the old total mass. Formula TCH2 applies fiber by fiber.
If instead births are independently copied, all original S_j records
and the product of their original weights must be retained. Neither
construction replaces the original source by a product chosen after
observing an output.

## 2. Independent Gaussian observations and exact factorization

Fix one physical time s and ONE terminal time T for every copy. All
copies must approach a fine observation at the same endpoint. Let the
actual Gaussian covariances be 2C_1,...,2C_k, independent across copies.
The C_j remain separate covariance variables. Write

    p_(j,i)=mu_s^i*p_(2C_j),
    h_j=sqrt(p_(j,0)p_(j,1)), H_j=int h_j,
    B_j=int p_(j,0)p_(j,1)/(p_(j,0)+p_(j,1)).             (TCH3)

The product-colored output densities and their Hellinger affinity are

    p_i^prod(y_1,...,y_k)=product_j p_(j,i)(y_j),
    h^prod=product_j h_j,
    F(s,C_1,...,C_k)=int h^prod=product_j H_j.             (TCH4)

These identities follow from independence CONDITIONAL ON THE ORIGINAL
COLOR. The joint color posterior need not be a product of the one-copy
posteriors; no such assertion is needed for Hellinger factorization.

At equal covariances H_j=H and B_j=B,

    F=H^k<=B^(k/2).                                   (TCH5)

More generally, if all C_j are below one declared common C_max in
Loewner order, data processing under the additional common Gaussian
convolution gives

    H_j<=H_max<=sqrt(B_max),    F<=B_max^(k/2).          (TCH6)

The prior in this comparison is the SAME original one-copy prior.
A compact predeclared family of normalized kinetic covariance shapes
and amplitudes has such a common upper covariance at each width.
Alternatively, for k=2 one may directly use
`H_1 H_2<=sqrt(B_1 B_2)<=(B_1+B_2)/2`.

## 3. The all-mark current is a sum of actual one-copy currents

On a positive Gaussian floor, let J_j denote copy-minus-physical for
the actual j-th row and its own shrinking covariance. Differentiating
the product with all physical times synchronized gives

    J_prod=sum_j (product_(ell!=j) H_ell) J_j.           (TCH7)

This is also obtained directly from the product Hellinger first
variation. For a mark in block j, every other output factor integrates
to H_ell; the j-th factor is exactly its original one-copy pairing.
Thus the formula keeps all original small, medium, and large receiving
marks and any canonical drift that belongs to the actual row. In the
SFF/GSP application the row is original increment-even with its stated
zero canonical drift. Nothing here transfers that convention to a
non-even ground row.

One precision is needed for unbounded Hellinger first variations.
For stable receiving tails, a positive receiving contribution can be
infinite at an atomic prior: even two Gaussian colors can give an
exponentially growing first variation in a physical mark. Therefore
TCH7 is first an identity on finite mark annuli with bounded-derivative
concave entropy regularizations, and then in every setting where the
displayed currents converge. In one-sided estimates, an infinite
positive physical receiving gain is retained as favorable, not declared
finite or subtracted from another infinity.

In particular, outside any fixed mark cutoff with finite row rate
K_j, the departure loss is at most K_j H_j by Euler homogeneity and
positivity of the two first variations. Its product contribution is
at most K_j F. The receiving gain remains nonnegative. Thus the safe
full-tail bound is

    J_prod|outside <= (sum_j K_j) F,                     (TCH8)

with the actual compensator/drift convention retained when splitting
the row. For an even symmetric cutoff, paired compensation gives no
extra odd drift. This is a full receiving-tail bound, not a deletion
of the outside marks. A hard-killing sink is different: its Hellinger
derivative is unbounded, and tensorization does NOT turn its total
mass into a bound for that sink. Use the full continued original law
as in SFF unless a separate exit payment is supplied.

## 4. Exact block coefficient potential and independent derivatives

For the local small-mark matrix part, take in each copy the SAME
bounded latent matrix label, with `lambda Id<=A_lat<=Lambda Id`.
Let M_j(C_j) be the positive MHD matrix potential from that copy,

    M_j=int h_j (A_(j,0)+A_(j,1))/2.

Its block product counterpart is

    mathcal M_j(C_1,...,C_k)
         =M_j(C_j) product_(ell!=j) H_ell(C_ell).          (TCH9)

Direct conditioning of the product-colored law gives exactly this
matrix: conditional on the global color, the j-th coefficient mean
depends only on y_j. Hence

    lambda F Id<=mathcal M_j<=Lambda F Id,
    Div_(L_j,C_j) mathcal M_j
         =(product_(ell!=j)H_ell) Div_(L_j,C_j)M_j.        (TCH10)

The derivative in C_j does NOT differentiate the other factors.
The covariance vector field consists of these k independent blocks.
No off-block diffusion or covariance derivative is asserted.

Let d_j and Kappa_j be MHD's original score difference and Gaussian
leverage in block j, and assume its copy matrix obeys
`0<=Theta_j<=lambda Id/4`. Multiplying MHD8 by the other affinities
and summing yields

    J_prod|local <= -(1/2)sum_j Div_(L_j,C_j)mathcal M_j
       -(lambda/32)sum_j (product_(ell!=j)H_ell)
                                      int h_j |d_j|^2
       +[(Lambda-lambda)^2/(2lambda)]
                                      (sum_j tr Kappa_j) F.      (TCH11)

If the local normalized small-mark flux has a physical prefactor
R^(2-sigma), multiply every term in TCH11 by that factor. Every
Taylor remainder and every outside mark remains through TCH7--8.
The auxiliary derivative holds the actual latent mark label fixed.

Identifying C_1=...=C_k before differentiating would change the
calculation. For example

    partial_C[H^(k-1)M]
       =H^(k-1)partial_C M+(k-1)H^(k-2)M partial_C H.      (TCH12)

The second term is precisely the extra term in the naive power
calculation. TCH11 is instead a sum of partial derivatives in the
independent block coordinates. Any later restriction to a diagonal
covariance path must account for TCH12; it cannot be used to erase
the additional boundary geometry.

## 5. Native width budget and selected fine faces

Use SFF's full original-law phase classifier, its fixed-alpha then
classical-j limits, and its declared compact amplitude/shape family.
At the common width R=e^(-z), its common dominating observation obeys

    int_(z0)^M B_max,z dz<=C,  M<=c_f/alpha,
    B_max,z<=C/z                                      (TCH13)

after its stated approximation errors have been removed. These are
the same-layer-cake estimates; no natural raw-X decoder is inserted.
For the pointwise inequality in TCH13, the prior is the unconditioned
full original law at that physical time, using SFF's uniform-time
fidelity. More generally that inequality may be used only at the EXACT
one-copy prior being tensorized if its uniform fidelity is established.
An estimate after averaging over original birth fibers is not such a
fiberwise bound. The integrated first inequality in TCH13 keeps the
original declared physical and birth weights at their actual granularity.
Thus for every fixed integer k>=2,

    int_(z0)^M F_z dz <= C,
    int_(z0)^M F_z dz <= C z0^(-(k-2)/2)  if k>2.       (TCH14)

The second inequality uses TCH6 and takes the supremum of
`B_max^((k-2)/2)` before the remaining B_max integral. It is a FINE-
WIDTH TAIL estimate; it does not pay the fixed coarse-width interval.
It applies to the unconditioned full-law prior just specified, or to
a source-fiber family with a separately proved uniform fiberwise
TCH13 bound. For arbitrary original S fibers known only through an
outer weighted B budget, only the first bound in TCH14 is asserted:
one must not replace an average of powers by a power of the average.

Pure variation of the normalized mark label is now also linear-budget
controlled. If its declared scale derivative has norm at most M1,
then MHD's fixed-observation label derivative gives

    ||partial_label mathcal M_j||<=M1 F.               (TCH15)

The other H factors do not depend on the coefficient label. Summing
over the fixed k copies and applying TCH14 prices this pure label
variation. Physical-prior, focal-map, moving-domain and observation
derivatives are separate terms and are not included in TCH15.

At a same-prior positive coarse Gaussian observation, each H_j has
the original compact-core positive floor. Thus the product floor is
their PRODUCT, with all pi_i^k factors kept; it remains positive for
fixed k. At a fine face, every block potential is at most Lambda F.
For k=2, SFF's log-uniform family and epsilon_z=eta_alpha/z therefore
give the same vanishing normalized fine estimate

    E_Pi [ ||mathcal M_j||/epsilon_z ] -->0.             (TCH16)

For k>2, even the pointwise B_max,z<=C/z gives a useful stronger
parameter option. Choose any declared z->infinity within the legal
prelimit range, set

    eta_z=z^(-(k-2)/4), epsilon_z=eta_z/z.

Then

    F_z/epsilon_z <= C z^(-(k-2)/4) -->0,
    epsilon_z z=eta_z -->0.                            (TCH17)

The product Gaussian density supremum has logarithm at most C+kQz,
so its inflation to exponent 1+epsilon_z tends to one as well. This
is a fine-face availability statement, not a new physical power-current
identity. Any exponent used in such a current must remain frozen
inside its declared branch, as in SFF.
TCH17 has the same exact-prior/uniform-fiber qualification as the second
bound in TCH14. The k=2 averaged SFF conclusion TCH16 instead follows
from the linear domination F<=B and is valid with the original outer
weights, without a new fiberwise power estimate.

## 6. A precise algebraic absorption of fixed Gaussian logarithmic losses

The tensor construction also has the following elementary consequence.
Let m>=0 and 0<=a<=a0 be fixed. If H_j<=H_max<=1/2, then for every
fixed k>=3 and any chosen block j,

    (product_ell H_ell) [log(e/H_j)]^m
                  exp(a sqrt(log(e/H_j))) <= C_(k,m,a0) H_max^2
                                                   <= C B_max.  (TCH18)

To prove it, write `psi(t)=t log(e/t)^m exp(a sqrt(log(e/t)))`.
Uniformly for a<=a0, psi is increasing on a sufficiently small fixed
interval (0,t0). If H_max<=t0, the left side is bounded by
`H_max^k log(e/H_max)^m exp(a0 sqrt(log(e/H_max)))`, and its ratio
to H_max^2 is bounded because k>2. If H_max>t0, psi is bounded and
H_max^2 has a fixed positive lower bound. This proves the claim.

Therefore ANY independently established one-copy Gaussian remainder
bound of the form

    |E_j|<=C H_j log(e/H_j)^m exp(a sqrt(log(e/H_j)))

multiplies, via TCH7, into a linear B_max width budget when k>=3.
TCH18 is not itself a proof of that one-copy remainder estimate and
does not cover constants growing with an unbounded receiving mark.
The full outside tail must still be treated as in TCH8 or more sharply.

## 7. What tensorization does not settle

The critical clock in TCH11 is the SUM of k actual leverage clocks.
At a common kinetic scale it is of the form `k C F/r`, not C F/r
with a disappearing constant. If one starts only with the scalar
inequality `H'>=-gamma H/r`, then its product consequence is exactly

    (H^k)'>=-k gamma H^k/r.

Taking the k-th root gives the original inequality. Powers alone do
not improve scalar Gronwall, and the product coarse floor also changes.

Each block covariance divergence still has MHD/CAS's lower surface,
angular sides, and physical-time weight terms. The common terminal T
is essential; independently choosing T_j would in general make only
the earliest copy fine at the physical endpoint. A tensor current on
a covariance diagonal requires the additional derivatives in TCH12.

Thus the established gain is specific: k=2 restores the native LINEAR
width budget for affinities and pure label variation; k>=3 additionally
absorbs fixed Gaussian logarithmic losses and provides TCH17's fine
parameter choice under its exact-prior qualification. TCH18's decorated
factor bound is pointwise linear in B_max and therefore remains valid
after the original outer fiber integration. The exact full nonlocal covariance/time/source
rectangle remains an unresolved obligation.

## Provenance

- HSC27 v1 `74dc261aae2f3241feed7219812d251b64e96b85` and MHD27 v1
  `c2e0d07b80642e25a6ac6931f9572e9bb28002da`: one-copy full-score
  local current and covariance divergence.
- SFF27 v1 `320742338a112dfbad318460c9729acc6d46aacc`: actual full
  original-law fine/width family, original weights and limit order.
- HGF27 v1 `15856c3b104f00bd29926dd7fe3ce26d971e369d`: homogeneous
  one-copy fine faces and the square-root width limitation.
- CAS27 v1 `0c2ff526ce761e9809a6dc9e3e0a24a1252fac06`: signed
  covariance sides and the moving kinetic weight ledger.

Root requested the full all-mark and original-mass chronology check.
Joint_current emphasized the common physical endpoint. The independent
covariance tensorization and TCH14--18 were derived here.

Version 1 (`7e994dd5e61dc6bb044732b69fde9e0ddef98d12`) is preserved in
`versions/alternative_original_color_tensorized_hellinger_current_v1.md`.
Independent review by joint_current required distinguishing SFF's
uniform-time full-law bound from an outer averaged source-fiber bound
before taking powers. Version 2 adds that exact-prior qualification to
TCH14's second bound and TCH17. The original-color construction, block
current, linear k=2 budget and pointwise decorated-factor lemma are
unchanged.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
