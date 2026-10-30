# Root audit of the universal bridge current, full-fraction error and weight edges

Date: 2026-10-30. Reviewer: `/root`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: Independent full reads and reconstructed
Gaussian change-of-variable, derivative, energy, determinant and Stieltjes
calculations. This is a mathematical audit, not formal verification.
CANDIDATE_VERSION:
- clock_universal_bridge_flux_score.md — Git blob `5f53bf5cf2693b6af3403aac5317655682e12dc7`.
- bridge_weighted_power_remainder.md — Git blob `0cca1c6efb84d707c3485c2c5349ed5f133bd127`.
- bridge_initial_fraction_energy.md — Git blob `6267e30688f1e491e8b8a2e58ba511da42d9d33c`.
- clock_weighted_entropy_chronological_edges.md — Git blob `58d9adaf175f08697b7715bfc9dd3e08013f41ac`.

VERDICT: NO_GAP_FOUND in the stated auxiliary scopes.
SCOPE_CHECKED_AND_NOT_CHECKED: Exact combined score, entropy-paid
non-Gaussian remainder over the full current bridge, its weighted power
budget, and the chronological edge bookkeeping. No unweighted complete
rectangle, spatial trace or exact-target Holder theorem is certified.

## 1. Universal combined score

The pushforward identity is obtained by testing against a smooth vector
field and integrating in the original Gaussian coordinate. Since DF=J
is symmetric, div_y(J^2 p_F)/p_F=J grad_x log p_B+div_x J. Subtracting
-F/u gives exactly R=b/u+(J-I)b-(J-I)B/u+Delta F. Scaling Y=sqrt(Q)F
and C=(Q/q)J^2 leaves -(V-Vpre)/(qu), independent of Q/q. The residual
has scale sqrt(Q)/q. The Gaussian multiplier estimate for |B|^2|J-I|^2,
together with BIE's two energies, pays it on every fraction interval
away from zero. Conditional mixing and Gaussian observation are valid
Jensen operations over the actual prehistory; they do not replace that
history law.

The full Gaussian score identity retains PLUS b grad_x m and PLUS
c grad_v m in the convolved displacement. The power derivative has
positive theta q Fisher term because the future observation covariance
is decreasing. Expanding the v m term gives -d(p-1)H/(2u). Neither this
term nor the incoming-velocity posterior may be discarded. The globally
integrable object is the displacement current; individual velocity
moments need not exist for small stable orders.

## 2. Initial fraction and entropy dependence

Evenness makes b(u,0)=0 and D^3 log h(u,0)=0. Thus b-Hx is cubic,
while b and Delta F are linear, at the origin. For the normalized
bounded tilt, its Gaussian L2 distance from one is controlled by true
entropy. Completing the square in the Gaussian Cauchy--Schwarz estimate
gives exp(|x|^2/(2-tau)) before taking the square root. Four derivatives
of log h therefore have the common bound C sqrt(Ent)exp(3|x|^2) on the
specified early interval. Products of derivative bounds retain a factor
sqrt(Ent), since entropy is structurally bounded.

At u<=1/24, squaring adds exp(6|x|^2), which is absorbed by half the
Gaussian decay. The cubic term divided by u has squared expectation
O(u), as does the linear term. This reconstructs E|R_u|^2<=C Ent*u
and its u^(-beta) integral for every beta<2. The terminal interval uses
the already paid BIE energies. Thus no artificial positive initial
fraction is required for this error estimate.

## 3. Power weighting and all clock sizes

Uniform positive bounds on J and F(0)=0 give a pointwise Gaussian upper
envelope for the actual current increment, at variance C q u. Averaging
this estimate over arbitrary prehistories and convolving retains a
density bound by the inverse square root determinant of the sum of
that traversed covariance and the auxiliary observation. The two
transverse directions (0,I) and (-hI,I) have determinant
(b C q u h^2)^d. If the remaining current covariance is retained too,
q u+q(1-u) pays the entire fraction interval uniformly.

Multiplication by m^(p-1) therefore costs at most
C q^(-d(p-1)/2)h^(-d(p-1)). The current weight min(q,1) makes its
small-q integral finite exactly under d(p-1)/2<1-sigma/2; the lag
integral requires d(p-1)<1. This is a weighted ERROR budget, with a
matching favorable Fisher term still required in any Young step.
The weight is additional to the ordinary operational length q.

## 4. The chronological terminal-start edge is real

On a fixed actual clock, w(u)=min(q_j,1) on each filled interval and
zero on its closed range has variation at most 2 sum min(q_j,1).
Its distributional derivative is the signed sum of the genuine
interval endpoints. Continuous entropy at positive Gaussian covariance
allows Stieltjes integration by parts, first for finite sums and then
by summable variation. This proves all terms of WCE4.

At the left endpoint of the terminal large interval, the remaining
covariance has only that interval's velocity direction. In terminal
physical coordinates it is pure velocity noise. Its entropy is exactly
the unpaid spatial trace after base heat removal. Two-direction
estimates for earlier physical intervals require h>0 and cannot be
inserted at h=0. A fraction weight that vanishes at the left endpoint
moves the same issue into its derivative; it does not remove it.

## Remaining obligation

Control the signed incoming posterior and any introduced weight edges
using the actual evolving prior, or obtain an unweighted, spatially
smoothed remainder estimate with a genuine telescope. These sources
make the obstruction explicit and do not resolve it.


## 5. Centered-error observation gain (BCG extension)

Additional frozen source: bridge_centered_error_gaussian_gain.md — Git blob
`9998e78cfa968ad45de11c45b0cd4da4d18a582a`. Root read and independently reconstructed this extension;
NO_GAP_FOUND in its stated centered quadratic estimate.

The actual frozen bridge has Poincare constant at most C q u: transfer
Gaussian Poincare through its bounded tilt and Lipschitz map. Common
Gaussian heat of a centered L2 label has posterior square D with
D'=-integral p|grad(q/p)|^2. Convolution adds at most t to the Poincare
constant, so integration gives D(t)<=c_P/(c_P+t)D(0). Full phase Gaussian
observation reduces exactly to the sufficient velocity statistic with
noise covariance (L0^T S^-1 L0)^-1; the orthogonal Gaussian residual is
independent. Jensen over actual prehistories preserves the resulting
min(1,q u leverage) gain.

Evenness makes the UFS error odd and hence centered. Its first moment
is instead (Q/q)[u^-1 E(F tensor F)-E(J^2)], generally nonzero. The
full-fraction BIF energy therefore pays the stated min(1,q leverage)
quadratic gain, with only one cancellation used. Integrating that gain
in stable q gives precisely a future-scale negative power whose average
is proportional to 1/h. Thus far smaller current marks are paid without
an artificial weight, while the matched-scale physical lag is still
critical. The later SDK/SDR bridge option makes this particular error
zero; the BCG statement remains valid for the original GTC bridge.
