# Every fixed scalar projection has an integrable time-erased occupation density

Date: 2026-10-27. Author: `/root/direct_hitting`.
Status: complete auxiliary candidate, author checked; independent review
requested. This is an ACTUAL-law estimate for the full increment-even
class, conditional only on existence of the stated process. It erases
the observation time and therefore does not solve CSO.

Inputs read completely: `velocity_slab.md`,
`3f65b913c359299715b94c7002dc9d2f8d9a5619` (VS1--VS3), and
`shell_response_20261026.md`,
`83949794a42407a05b5837b323d3658507410629` (the exact surviving
velocity-pair energy SR8.1). I also read
`time_erased_receiver_overlap_20261026b.md`,
`e91b425bb6888dacfa0fdf22901543169ad655b8` (TER): it proves a lower
common spatial submeasure for specified receiver populations. The new
estimate below is a uniform upper-integrability statement for every
fixed scalar projection. It uses elementary martingale upcrossings
and the one-dimensional occupation change of variables.

## TPD1. Actual-process hypotheses and the fixed-slope theorem

Let (X_t,V_t) be an existing kinetic process with dX_t=V_t dt. Its
velocity is a pure-jump semimartingale, with no continuous martingale
part and zero drift under symmetric truncation at |j|<=1. Before a
stopping time zeta<=T its predictable jump density is increment-even
and lies between lambda and Lambda times |j|^(-d-sigma), 0<sigma<2.
It may depend predictably on the full past. Assume |V_0|<=R_0 and

\[
                      |V_t|\le V_*\quad(t<\zeta).          \tag{TPD1.1}
\]

The stop may include the actual spatial/velocity exit, with its
overshoots retained. Only pre-stop characteristics are used below.
The backward sign dX=-V dt is covered by reflection.

Fix a unit vector e and a scalar c with |c|<=A. Define the time-erased
scalar occupation

\[
 \mu_{e,c}(E)=\mathbb E\int_0^\zeta
                  \mathbf1_E(e\cdot X_t-ct)dt,
                       \qquad E\subset\mathbb R.           \tag{TPD1.2}
\]

Let kappa>0 be the structural velocity-slab exponent in VS3. There is
a constant C, uniform in e,c and the measurable coefficients, such that

\[
       \boxed{\quad
       \mu_{e,c}(E)\le C|E|^{\theta},\qquad
                    \theta={\kappa\over\kappa+2}>0.
       \quad}                                             \tag{TPD1.3}
\]

Here E is any Borel set of finite Lebesgue measure; for |E|>1 use the
trivial total mass T. Constants depend on d,sigma,lambda,Lambda,T,
R_0,V_*,A. No initial spatial density is assumed, and X_0 may be a point.

In particular mu_(e,c) has a density f_(e,c) with the uniform bounds

\[
        \|f_{e,c}\|_{L^{q,\infty}(\mathbb R)}\le C,
                   \qquad q=1+\kappa/2>1,                 \tag{TPD1.4}
\]

and a uniform strong L^r bound for every fixed 1<r<q. This holds for
EVERY fixed slope c in a compact range, not merely almost every slope.
In d=1, e=1,c=0 gives an actual spatial occupation density after time
is erased. It is not a density at a fixed physical time.

## TPD2. Strong spatial crossings are paid by velocity upcrossings

Write Z_t=e dot X_t-ct and W_t=e dot V_t-c, so Z'=W almost everywhere.
Fix 0<epsilon<=1. First consider a path interval with no velocity jump
larger than one. On that interval W is a scalar square-integrable
martingale plus its initial constant, stopped before the inherited
killing event or the next large jump. At its terminal time, the small-
jump martingale is bounded by

\[
                          B=V_*+A+1.                      \tag{TPD2.1}
\]

An exit caused by a small jump overshoots by at most one. If the interval
ends with a large jump, use the small-jump martingale's terminal value,
which equals the left limit before that large jump. Thus no moment of
the large-jump overshoot is being assumed.

For a bounded scalar martingale M, the expected number of completed
upcrossings of [0,epsilon] is at most C B/epsilon. Here is the direct
trading proof needed in this application. Hold one unit after M first
reaches a value <=0, sell when it reaches a value >=epsilon, and repeat.
For any finite truncation of this strategy, every completed trade gains
at least epsilon, while the unfinished trade loses at most 2B. The
holding process is predictable and bounded, so its martingale integral
has expectation zero. Therefore epsilon E U<=2B. Monotone convergence
removes the truncation. Reflection gives the corresponding downcrossing
bound on [-epsilon,0]. These assertions hold conditionally at a stopping
time at which an interval is started.

For almost every spatial level y, every time with Z_t=y and W_t>=epsilon
is an ordinary upward crossing. Between two such upward crossings,
Z must decrease somewhere, so W is negative at an intermediate time;
the later positive crossing then completes an upcrossing of [0,epsilon]
by W. Hence the number of these strong positive crossings is at most
one plus the velocity upcrossing count. Similarly, the number of strong
negative crossings is at most one plus the velocity downcrossing count.
The exceptional spatial levels arising from velocity jump times form
a countable set on each path and do not affect the following Lebesgue
change of variables.

Now split the actual path at its |j|>1 velocity jumps. Their predictable
rate is at most C_(d,sigma)Lambda, so their expected number before zeta
is at most CT. Between them the compensated small-jump process has
exactly the martingale property just used. Each interval starts with
an alive velocity in B_(V_*). Summing the conditional upcrossing bounds
therefore gives, for almost every y,

\[
 \mathbb E\#\{t<\zeta:Z_t=y,\ |W_t|\ge\epsilon\}
                            \le {C(1+T)B\over\epsilon}.   \tag{TPD2.2}
\]

The count is a regular-level multiplicity. It may equivalently be
defined by truncating to finitely many crossings and then increasing
the truncation; the preceding bound makes it finite almost everywhere.
No monotonicity of the full spatial path is assumed.

## TPD3. Coarea, slow velocities, and the weak-L^q consequence

Before killing, Z is Lipschitz because |W|<=V_*+A. The elementary
one-dimensional area formula gives

\[
 \int_0^\zeta\mathbf1_E(Z_t)\mathbf1_{\{|W_t|\ge\epsilon\}}dt
 =\int_E\sum_{t<\zeta:Z_t=y,\ |W_t|\ge\epsilon}
                                          {1\over|W_t|}dy. \tag{TPD3.1}
\]

One may obtain the same formula by covering continuity points of W
with nonzero speed by countably many monotone intervals and applying
the usual change of variables there. Countably many jump times and
zero-speed times do not contribute to the restricted integral.
Tonelli and (TPD2.2) imply the uniform strong-speed density bound

\[
 \mathbb E\int_0^\zeta\mathbf1_E(Z_t)
                    \mathbf1_{\{|W_t|\ge\epsilon\}}dt
                                  \le C\epsilon^{-2}|E|. \tag{TPD3.2}
\]

VS3, with projected velocity center c, bounds the remaining slow-speed
occupation by C epsilon^kappa. Therefore

\[
               \mu_{e,c}(E)
                  \le C\{\epsilon^\kappa
                                      +\epsilon^{-2}|E|\}.\tag{TPD3.3}
\]

Choose epsilon=|E|^(1/(kappa+2)) for 0<|E|<=1, and let epsilon tend
to zero for a null E. This proves both absolute continuity and TPD1.3.

If f is the resulting density, applying TPD1.3 to {f>lambda} gives
|{f>lambda}|<=C lambda^(-1/(1-theta)) for large lambda; the mass bound
integral f<=T handles small lambda. This is (TPD1.4). Interpolating
that distribution estimate with the L^1 mass, or integrating its
layer cake directly, gives the claimed strong L^r bounds for 1<r<q.

## TPD4. Deterministic moving fronts with bounded-variation speed

There is also a version for

\[
 Z_t=e\cdot X_t-a(t),\qquad
 a(t)=a(0)+\int_0^t b(s)ds,                              \tag{TPD4.1}
\]

where b is a deterministic bounded function of bounded variation,
using its cadlag version. In this case W=e dot V-b is a martingale
between large jumps plus the deterministic finite-variation drift -db.
The same trading argument gives the upcrossing bound with the extra
cost TV(b)/epsilon. Summing intervals can charge the total variation
only once; even the coarser bound charging it once per interval is
uniform because the expected interval count is at most 1+CT. Hence
the strong-speed bound (TPD3.2) survives with constants depending on
||b||_infinity and TV(b).

To pay the moving slow slab, use SR8.1. If mu_t^e is the surviving
projected velocity marginal, for some structural beta in (0,1),

\[
       \int_0^T I_\beta(\mu_t^e)dt\le C,
 \qquad I_\beta(\mu)=\iint|v-w|^{-\beta}\mu(dv)\mu(dw).   \tag{TPD4.2}
\]

For ANY deterministic measurable center b(t),

\[
 [\mu_t^e\{|v-b(t)|<\epsilon\}]^2
                       \le(2\epsilon)^\beta I_\beta(\mu_t^e).
\]

Cauchy--Schwarz in time therefore bounds slow occupation by
C epsilon^(beta/2). Repeating TPD3 gives

\[
 \mathbb E\int_0^\zeta\mathbf1_E(e\cdot X_t-a(t))dt
                    \le C|E|^{\beta/(\beta+4)},             \tag{TPD4.3}
\]

and a weak-L^(1+beta/4) density. This includes arbitrarily many changes
of front speed when their total variation is bounded. A path-dependent
front chosen using the sampled trajectory is not covered: its slow
slab cannot be replaced by the deterministic-center pair estimate.

## TPD5. Scope and exact surviving obstacle

All velocity jumps, including arbitrary state-dependent small jumps,
remain in the original law. Large jumps were used only to decompose
the proof into bounded martingale segments; they were neither suppressed
nor conditioned away. The kernel is used only before the actual stop.

For TER's specified fresh receiver populations, the conditional version
can be applied after fixing the original source record: each receiver
has the correct original kernel and an inherited stopping rule. It
provides an upper-integrability counterpart to TER's common spatial
lower measure. It does not identify the physical observation times at
which the two populations visit the same position.

The statement is compatible with lack of density or uniform integrability
for the JOINT (t,x) occupation and with terminal focusing. In dimensions
above one it concerns each scalar projection, not a full d-dimensional
spatial density. Its all-slope conclusion is also compatible with
singular spacetime measures whose scalar projections are integrable.
Neither the temporal reveal defect in TER4 nor the same-clock common
mass required by DSC/CSO is controlled here.
