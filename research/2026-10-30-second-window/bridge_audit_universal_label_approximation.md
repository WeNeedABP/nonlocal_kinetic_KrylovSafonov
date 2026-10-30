# Independent audit: universal label and fixed-cost approximation

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Source: `geometry_universal_label_and_fixed_cost_approximation.md`,
frozen Git blob `3c7608d74fe4519acbce8d435d434019845a9ae0`.
Status: **NO GAP FOUND in ULC1--6 or the fixed-cost scope.**

The full original OLU source was reread for this audit:
`../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md`,
Git blob `dff516979027fa63cb85d0d789f7e5fd17514f06`.
GVR4's corrected full-law receiver argument was also reread. The
universal-label claim uses more than mere small optimal Bayes risk:
it uses the same explicit deterministic classifier under every law.

## ULCA1. The classifier is independent of cost and law

OLU2 constructs the two spatial level sets of

    m_alpha(t,x)=average_(a in B1) b_alpha(t,x,a)

at levels epsilon and 1-epsilon, with epsilon=alpha s/[16(1+sigma)].
The nearest-level-set decision rule at a Gaussian observation point
is therefore determined by the sharp field, alpha, and s. Count and
velocity cutoffs only estimate its error. They do not enter the rule.
A Borel tie and empty-set convention can be fixed once.

GVR4 retains exactly those fields, levels, and geometric separation.
Its low receiver cost C alpha gives the explicit classifier error

    K(C)[ell(s)^2/s]^theta

for s above a C-dependent threshold and alpha s<=1+sigma. The GCV
class supplies at least the same bound. Thus the input needed by ULC
is valid for the actual full laws, not merely for a law-dependent
optimal posterior classifier.

## ULCA2. Extracting before choosing laws is legitimate

The L1 predual of L_infinity((0,T) times R^d) is separable. The bounded
unit ball is consequently weak-star compact and metrizable. Extracting
a diagonal subsequence for the countable radii r_j=e^(-s_j) gives
beta_(n,s_j) weak-star converging to one beta_j in [0,1] for every j.
This extraction depends only on the deterministic sharp sequence and
can refine an already chosen baseline subsequence.

For any later sequence of actual laws with one fixed cost bound C,
continuous-position path convergence and binary-tag convergence imply
L1 convergence of each tagged Gaussian density at the fixed radius
r_j. This is precisely OLU4's argument: Gaussian translations are L1
continuous, or alternatively pointwise convergence and equality of
total masses give Scheffe convergence. The time variable is retained;
weak occupation convergence alone would not suffice.

In the classifier error pairing, the density error is bounded by its
L1 norm. The remaining pairing uses the fixed limiting density, hence
passes by weak-star convergence of beta_(n,s_j). This proves ULC2 for
EVERY later limit with that fixed C. An uncountable simultaneous weak
convergence claim is unnecessary: the deterministic beta subsequence
has already been selected, and the same argument applies separately
to each candidate limit.

## ULCA3. One Borel label for the entire finite-cost union

Convolve beta_j in space by the corresponding Gaussian and denote the
result by h_j. For a binary I, conditional expectation over the Gaussian
noise preserves the absolute classification loss exactly:

    |h_j(t,X_t)-I|
      =E_G |beta_j(t,X_t+r_j G)-I|.

Thus ULC3 follows from ULC2. Choosing sum_j f(s_j)<infinity is possible;
s_j=2^j works for the displayed logarithmic rate. For a fixed C the
finitely many indices before its threshold do not affect summability.
Tonelli gives sum_j |h_j(t,X_t)-I|<infinity for dt times P-almost every
point. Therefore h_j(t,X_t) converges to I under every such P.

The single Borel function

    chi(t,x)=1_(limsup_j h_j(t,x)>1/2)

then reads the initial tag under every member of the union of finite-C
limit classes. Separate laws may have separate null sets. This does
not require taking an uncountable intersection of full-measure sets.
The same function is defined globally before those laws are chosen.

For a fixed C the cluster set is compact in the retained path/control
topology: uniform tightness makes it relatively compact, and a diagonal
choice from arbitrarily far prelimit indices proves closedness. The
union over C need not be closed. The proof does not assert otherwise.

## ULCA4. Uniform matching-law smooth approximation at fixed cost

At each fixed j, h_j is bounded between zero and one and obeys

    |h_j(t,x)-h_j(t,y)|<=C min(1,|x-y|/r_j)
                       <=C r_j^(-beta)|x-y|^beta.

The common actual-law moment estimate and X'=V give

    E|X_t-X_(t-u)|^beta<=|u|^beta E sup_(s<=T)|V_s|^beta
                       <=C|u|^beta.

On an interior band [a,b], convolution in time with a mollifier of
width delta<min(a,T-b) can therefore be estimated on the SAME path:
compare h_j(t-u,X_t) with h_j(t-u,X_(t-u)), and then use ULC3 on the
shifted time band. The latter band remains inside (0,T), so its error
is at most the full-time error. This proves

    E integral_a^b |h_(j,delta)(t,X_t)-I|dt
       <=T K(C)f(s_j)+C(delta/r_j)^beta

uniformly over the fixed-C class. No regularity in time of beta_j or
chi is used. Gaussian spatial convolution followed by smooth time
convolution produces a smooth function in both variables; mixed
derivatives follow by differentiating their integrable kernels.

A spatial cutoff changes the occupation error by at most C R^(-beta)
using the common maximal position moment. A compact time cutoff can
be chosen equal to one on [a,b]. This gives compact smooth common
approximants and the precise ULC6 bound. Their derivatives can be very
large, as the source explicitly records.

## ULCA5. What is and is not improved

Bounded-payoff global optimizers have a cost bound determined by the
payoff amplitude, uniformly in its complexity. All their limit laws
therefore share this preselected label, and its smooth approximation
error is uniform over the matching fixed-C class. This removes the
self-indexed approximation issue for THAT class; it is stronger than
mere readability under a fixed countable list of laws.

FPS's exact finite-probe laws have costs C_family alpha, where the
constant depends on the selected probes. ULC6 has K(C_family) in its
error, and the probe derivatives worsen as the observation radius
shrinks. Choosing the approximant and then inserting its resulting
FPS cost is still circular. No uniform family cost, likelihood bound,
or relative entropy bound is supplied by ULC. In particular the
countable scalar closure and the original Holder conclusion remain
unproved.
