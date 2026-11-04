# Independent audit of the temporal-variation debt

Date: 2026-11-04. Auditor: `/root/communication2`.

Audited TVD: `counter_faithful_proxy_temporal_variation_debt.md`, exact
Git blob **`5cb41fbb76bc87e9cc82285514a26262c9f34a67`**, 9290 bytes.
The complete source was read and its hash checked. The following
supporting sources were also inspected at their exact saved versions:

- OSD, `../2026-10-28-window/label_rigidity_original_law_spatial_domination.md`,
  **`40a62e217e9118f54d889d1f7dd9528051782d2c`**, read completely.
- VPD, `counter_faithful_proxy_spatial_variation_debt.md`,
  **`148e0ea29ca0fd471d4c6eb249db3a9e9c2660cd`**, read completely.
- OLU, `../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md`,
  **`dff516979027fa63cb85d0d789f7e5fd17514f06`**, its exact OLU1--2
  hypotheses and receiver/count estimates reread. This source had
  already been read in full in the present investigation.

Verdict: **NO_GAP_FOUND within the stated one-dimensional necessary
variation estimate.** It is not a temporal-variation upper bound or
a same-time overlap theorem.

## 1. Uniform original occupation on every short interval

At each deterministic restart s, the immutable tag still has its
initial mass. The assumed uniform beta moment implies

\[
 P(I=i,|X_s|\le R,|V_s|\le R)\ge p_*/2
\]

with one R for all s and both i. The event is in the actual sigma
algebra at s. No conditional moment of the future or first velocity
moment is used. OSD permits exactly such an initial event and permits
the retained history-dependent row after the restart.

In OSD's construction, choose its small cutoff ratio epsilon first.
For an interval of length h<=1, setting L=C_0/h meets the remaining
conditions uniformly if C_0 is large enough. In particular L>=16R,
the large-jump hazard times h is at most
C epsilon^(-sigma) C_0^(-sigma) h^(1+sigma), and both endpoint
position inequalities involve only the fixed product Lh=C_0.
Thus the endpoints of the final monotone segment lie on opposite
sides of the fixed interval B.

The underlying OSD probability estimate reconstructs directly.
On each half interval the selected large channel has a deterministic
lower intensity of order L^(-sigma); the total large intensity is
bounded above. Conditional survival before and after its jump gives
a probability of order h L^(-sigma). The conditional small-martingale
failure bound is C h epsilon^(2-sigma)L^(-sigma), so epsilon can be
chosen before L to leave a positive fraction of this one-jump
probability. The second half is paid conditionally on its entire
incoming history. Their joint probability is consequently at least
c h^2 L^(-2sigma). A single global subtraction from the two-jump
probability would not suffice, and TVD does not make that substitution.

On the successful final segment, 2L<=V<=4L and X crosses all of B.
The pathwise change of variables therefore contributes at least
Leb(E intersect B)/(4L). Combining the three costs gives

\[
 E[1_{I=i}\!\int_s^{s+h}1_E(X_t)dt]
 \ge c h^2 L^{-1-2\sigma}\operatorname{Leb}(E\cap B)
 =c' h^{3+2\sigma}\operatorname{Leb}(E\cap B).
\]

This confirms both the exponent 3+2sigma and its uniformity over the
restart times and admitted laws. The proof never changes the physical
population and only erases time within the stated interval.

## 2. Finite measurable choice of the time cell and tag

Temporal continuity makes each section's variation, supremum and
infimum measurable in x through countable dense time sets and rational
partitions. Thus the good set G and the finite first-choice sets
E_(j,i) are measurable. Under the usual Borel interpretation of the
joint measurability assumption they are Borel, as needed by OSD.
In the actual classical-profile application the functions are jointly
continuous on compact interior rectangles, so this issue is automatic.

If A=int_B Var_J m is finite, G={Var_J m<=2A/|B|} has measure at
least |B|/2. For A=0 its zero-variation subset has full measure.
With N=1+ceil(16A/|B|), each x in G has a time cell whose variation
is at most 1/8. Its values lie in an interval of length at most 1/8,
so one of the two tags has deficit at least 1/4 throughout that cell.
Selecting the first such cell/tag pair in a fixed finite order
produces disjoint spatial sets whose union is G.

Apply the uniform short-interval occupation bound to each fixed
selected spatial set on its corresponding deterministic time cell.
Summing is legitimate: different time cells are disjoint modulo their
dt-null endpoints, and different tags are disjoint. The resulting
contributions are bounded above by the original total deficit. Hence

\[
 e_m\ge(c_B/4)(|J|/N)^{3+2\sigma}|G|
       \ge c(1+A)^{-(3+2\sigma)}.
\]

This proves TVD3 and its stated inversion. In particular the finite
selection incurs no extra factor N: the Lebesgue masses of the
selected sets sum to |G|, rather than each being replaced by a separate
lower bound.

## 3. The exact OLU deficit and the final power

OLU2.1 is a receiver estimate on the ORIGINAL law with the record cap
N_(t-)<n and velocity bound |V_t|<=R. Outside those restrictions the
bounded deficit costs only its original probability. In dimension one,

\[
 E\int_0^T|m_\alpha(t,X_t)-I|dt
 \le C(1+R)^{1+\sigma}(n+1)\alpha
                 +CR^{-\beta}+T P(N_T\ge n).
\]

The record cap does not stop or condition the actual phase law. The
fixed selected channel has the stated Chernoff upper tail. Taking
n of order log(2/alpha) makes that tail at most alpha squared for
small alpha. With z=alpha(n+1) and
R=z^(-1/(1+sigma+beta)), both main terms are bounded by
C z^(beta/(1+sigma+beta)). Thus TVD9 follows with exactly
theta=beta/(1+sigma+beta).

The deficit restricted to J x B is at most this global deficit.
Substitution into the already proved variation lower bound gives

\[
 \int_B\operatorname{Var}_J m_\alpha(\cdot,x)dx
 \ge c[\alpha\log(2/\alpha)]^{-\theta/(3+2\sigma)}-C.
\]

Continuity of the clipped individual common profiles supplies the
required temporal sections. Where the individual classical clipped
profiles give local W^(1,1) sections, identifying this variation with
the integral of the absolute time derivative is valid. No uniform
bound for that derivative is assumed or proved.

## 4. Exact scope

The argument applies to the same finite-alpha proxies and the same
actual-law deficit throughout. It does not pass to an unspecified
Lebesgue representative of a limiting classifier. It also does not
turn the successful crossings into simultaneous color mass, or infer
a density for their random times. A temporal-variation upper bound
strong enough to contradict the displayed power debt remains a
separate mathematical obligation.
