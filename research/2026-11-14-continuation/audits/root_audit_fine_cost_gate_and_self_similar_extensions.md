# Root audit: complete cost gates and self-similar amplitude extensions

Date: 2026-11-14 UTC. Reviewer: /root.
Status: PASS at the precise scopes below. This is a written mathematical
audit, not formal verification and not a resolution of the target.

## Exact versions reviewed

| Source | Git blob |
|---|---|
| MCF, mean-cost-gated complete fine budget | `6089f1d8d659daccad4dc4132495015b6910bfac` |
| PCL, common-focal future cost | `220cbeaefadbd7f3d512ba72298355b5877ae06d` |
| PCA, accepted reaction budget | `6b5105fb505b8d4fa30fff5fbaebdf8870189ee1` |
| SMT, spatial martingale tail energy | `84fb78795e74c6a8254fd4b95bbaf190688b0ddb` |
| SAT, full velocity tails | `da3d31300360dfcbabbcde65d896f8c6111dcdc1` |
| DRC, diffuse rare-color countertest | `a80fc3ce39ac6544847dcbfa6333ec6bb37dd3a8` |
| FCF, original-law common cost fields | `a7308ded19b71a92defa07da448a2016c910e3e8` |
| SCT, sublinear prefixes for every fixed phase label | `429d6a11ce327f1a49dc8e08aefae0efd33abb5d` |

The source files are in the adjacent notes directory. Their filenames
and other independent audits are indexed in SOURCE_INDEX.md. FCF is the
new common fine-cost field, distinct from the earlier compact-feedback
calibration called CFC.

## 1. Mean-cost acceptance really proves the complete fine budget

I reconstructed the weighted population ledger in MCF. The complete
running cost includes both the sharp spatial classifier error and the
entire velocity/reference displacement tail. Its original-law future
potential retains the bounded ground potential. At a fixed positive
prefix this potential is bounded and the displayed Duhamel equation is
legal without differentiating the sharp classifier.

The acceptance gate is applied to BOTH true receivers before forming
the common raw focal birth. Therefore their raw colored outputs remain
equal, with factor a lambda a_0 a_1. Each accepted receiver costs at
most its own current color mean plus epsilon. Uniform deaths subtract
exactly that color mean times its accepted birth rate. This is the
required cancellation; a mere bound on total mass or mean event rate
would not establish it. The bounded ground normalization contributes
only the displayed structural Gronwall factor.

The total selected intensity is at most C P/(tau z). Its epsilon cost
integrates to epsilon P log(M/z_min), and the specified epsilon_M pays
it uniformly. The initial horizon cost is evaluated on the common
ORIGINAL population, so the original layer-cake estimate applies there.
It is not reused for a new horizon-dependent population. The resulting
uniform complete fine budget is valid for the defined gated family.

The reaction omitted by the gate remains T_rej/tau in its current.
MCF does not transfer the ungated CRR lower barrier to this family.

## 2. Actual common-focal receivers necessarily pay future cost

I checked PCL's comparison along the original even kinetic law. The
stable maximal estimate controls the full increments and does not
truncate the initial receiver velocity. The exact focal identity is
F_s-F= tau_s(V_s-w)+integral_b^s(V_r-w)dr. On the good event this is
O(tau_b^(1+1/sigma)), independently of w. The Student ground ratio is
bounded below there because the velocity increment is at most one at
the chosen fine ages. Large initial velocities remain paid by the full
displacement part of the cost.

The future-age interval must satisfy c_sep b_*<1+1/sigma. PCL retains
this restriction; the native c_sep=1/4 permits the displayed factor-three
band. The two near-focal opposite good spatial levels cannot coexist
on that event. Positivity then supplies a cost at each future age, and
integrating dz gives c min(z,M-z). No frozen artificial receiver is
substituted for the actual continuation.

Consequently an MCF pair cannot pass both gates if its two permitted
costs sum below that lower bound. This is empty acceptance support,
so dividing by a conditional acceptance probability cannot repair it.
PCA follows by combining the resulting support restriction in z with
T_acc<=C P/z and the original initial horizon-cost budget. Only the
ACCEPTED reaction is controlled. Neither result gives a lower bound
on the original T_chi or refutes the target.

## 3. The self-similar martingale argument uses one correct gap form

For each cylinder scale, SMT's gap operator acts on the same velocity
input space and the same independent residual spatial prior. The
conditional terminal X used to average c(X,v) is a DIFFERENT variable
from that residual X'. This distinction is essential. Positivity of
the amplitude gap permits Hilbert-space Jensen before summing cylinders.
After multiplying by the cylinder probabilities, Tonelli converts that
sum to a sum along each original X branch. The bounded overlap of stable
amplitude intervals pays it by the terminal label's squared norm.

The remaining within-cylinder label fluctuation is bounded in its
own positive gap form by its L2 norm. Its sum is exactly the displayed
spatial martingale tail cost, with at most a structural logarithmic
stopping-interval factor. Orthogonality gives
D_x(c)=sum_n n ||Delta_n c||_2^2. Finite total martingale square variation
alone does not imply this stronger weighted condition. The Hölder-label
bound and carried-label mollification have the stated scope.

The probability weights are valid for gamma=1. For gamma>1 the factor
w_C^gamma ell_C^(-d(gamma-1)) survives the change of variables, so this
proof does not supply BSD's entropy fine face.

## 4. Full tails and the rare-color countertest

In SAT the cylinder threshold C_0 grows linearly with 1+R. The main
Stieltjes overlap and fixed u interval do not grow with R; only the
coarse logarithmic age interval contributes log(1+R). The full stable
decoding-tail contribution is integrable. For the removed velocity
mass delta_R, the output density and numerator errors are exactly
delta_R and at most B delta_R. The perspective derivative bound on
|q|<=Bp gives 3 B^2 delta_R at each amplitude. Both amplitudes are
paid, giving the displayed 6 B^2 L delta_R error. Optimizing with a
positive moment gives log-log growth; fixing R before taking L to
infinity gives sublinear growth for every fixed velocity probability.
Neither is a uniform constant bound over the entire age half-line.

DRC uses fixed smooth separated shapes and rare mass 1/log(1/a).
The abundant color sees a bounded positive off-diagonal Green kernel,
while the rare diffuse color collects logarithmic local kernel mass.
Its exact squared posterior is therefore bounded below on a fixed set.
The normalized reaction is at least c/log(1/a), of the same order as
the rare color mass. This contradicts the proposed extra logarithmic
discount, with complete kernels and tails retained. These frozen focal
priors do not have the original native product-source chronology.

## 5. Common fields have paid ordinary work, not a paid singular trace

I independently checked FCF's two generators. For the complementary
average, differentiating its deterministic denominator gives
D_Q U=m_tau(U-phi)/(tau D_N). For F=k_0/S, the jump product rule gives
D_Q F=(F B-b_0)/(tau S)-Gamma_Q(E,F)/(1+E), where
E=(S-D_N)/D_N. The extra denominator bracket is real. Its ordinary
work is paid by the separate nonnegative E equation and the square
identity, absorbing half the Gamma_Q F term. The bounded ground
potential stays in these identities.

Horizon/time Fubini uses only the original population and the actual
triangular domain. It gives O(1/N) ordinary generator and square work
on an observation prefix M<=N/2. A fixed-floor reaction replacement
can cost exp(M), and FCF displays that cost. PCL gives receiver
separation only z/N. Dividing by it and applying Young creates the
term N^2 Gamma_Q F/z^3. Ordinary O(1/N) work does not control that
singular trace by a vanishing error. The direct pair-cost differential
also retains (q_0-q_1)du. The note correctly leaves the original signed
receiver current open.

## 6. Finite-depth refinement and arbitrary fixed labels

SCT retains only stopping words whose parent scale exceeds C_0 h_f.
Since the parent scale is at most r_max^(n-1), the depth is at most
C log(H/h_f)+C, independently of the velocity cutoff R. Therefore
SMT's residual cost can be restricted to that finite martingale-tail
sum. Its Cesaro average tends to zero for each fixed L2 label.
The full velocity truncation error is still paid before taking R
to infinity. This proves the stated sublinear logarithmic-prefix
bound for a fixed bounded phase label and any velocity probability.

The second proof also checks: all amplitude gaps are positive
contraction forms on ONE fixed input L2(mu), so their integrated
square-root satisfies the triangle inequality and the approximation
error is at most sqrt(L)||c-d||_2. Bounded finite-depth labels are
dense and have the SAT sublinear bound. This proves the qualitative
conclusion for every fixed L2 label. Neither proof supplies uniform
spatial martingale convergence for a changing native family. The
example of slow tail convergence concerns the displayed upper-bound
cost, not an unproved lower bound for the actual amplitude integral.

## Target status

All eight results above are useful scoped statements. The original
RKR10/PCC6 signed current, a compatible fine budget and full source
gain for an augmented family, or a complete actual-law entropy
alternative remain necessary. No complete proof or classical
counterexample at one fixed structural tuple is supplied here.
