# Independent reconstruction of the time-dependent row-baseline extension

Date: 2026-10-28. Reviewer: /root/counterprobe, a separate live agent from
the author /root/row_budget. This is written mathematical scrutiny, not
formal verification or an external expert certificate.

CANDIDATE_VERSION: row_time_dependent_baseline_extension.md,
Git blob d7087281645b86ebc513c4982eef328046d62063.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Read the full RTB source and its local
RWC, RGL, ROR, RSH, TBI, and EAD dependencies; independently reconstructed
the new compactness, inhomogeneous additive-noise density, and clock-sign
steps. Asked the author to make the elapsed-time pullback explicit; the
frozen version above includes that clarification.

VERDICT: NO_GAP_FOUND in the time-dependent-baseline extension, conditional
on the explicitly imported RSH/STF/STE/DSC/LSP/EAD theorem chain at its
stated hypotheses. No unrestricted Hölder theorem is certified here.

## Exact source versions inspected

- RTB: row_time_dependent_baseline_extension.md,
  d7087281645b86ebc513c4982eef328046d62063.
- ROR: row_original_classical_martingale_realization.md,
  e1d7c45d9de47a7899638bd64c6e40d005e209c3.
- RWC: row_window_relaxed_control_compactness.md,
  0dfee25cd2776db1ec0aafe0ca448dabf98a2b7b.
- RGL: row_global_budget_label_rigidity.md,
  f18492da89be9258408d089995d243a0f6e579d7.
- RSH: row_sliding_window_holder_theorem.md,
  1805851cd202b635b6dfee9f82de9c7f6a122445.
- TBI: truncated_baseline_interlacing_density.md,
  289c16f3fa2521eea1e591e26979c92315bf116f.
- EAD: ../2026-10-28-window/entropy_approximation_square_dini.md,
  01b85bee9cf659fa60f1be7253d29aa7fa47751e.

Paths not beginning ../ are in research/2026-10-28-continuation.

## Scope checked and not checked

Checked: preservation of a deterministic time-dependent baseline through
joint relaxed actual-law limits; annular closed constraints and their
barycenters; applicability and uniformity of the stated EAD entropy input
under deterministic conditional restart and kinetic dilation; the actual
finite-interlacing construction with merely Borel physical-time baseline;
its phase density and source-null-set interface; the exact reverse-time
pullback; and the RTB contradiction sequence's additional dependencies.

Not re-proved: the full inherited EAD entropy rectangle and its external
heat-kernel source, the sharp-profile and two-anchor results STF/STE/DSC,
or the entire original RSH theorem chain. These remain imported results,
not conclusions created by this audit. I inspected RGL's use of EAD and
RSH's use of ROR to ensure the time-dependent extension adds no new
premise there.

## 1. The deterministic first marginal survives pathwise

Let U be RWC's weak-star compact metrizable interval of even multipliers.
The deterministic measures

    lambda_n(dt,da)=dt delta_(a_n(t))(da)

lie in a compact metrizable set with fixed time marginal dt. Select their
deterministic weak limit lambda first. In any subsequent joint law limit
of (tag,phase path,eta_n), the map

    eta -> projection_(t,a) eta

is continuous. Its value for eta_n is exactly lambda_n, not a random
measure. Therefore the law of this projection converges to the point
mass at lambda. The limiting projection equals lambda almost surely.
This is the required pathwise assertion, not just an expectation identity.

Disintegrating lambda=dt mu_t and eta=dt q_t yields, for a countable
determining class of continuous functions on U, equality of the
q_t first marginal with mu_t at dt times probability-a.e. points.
A single common null set suffices for the countable class. Predictable
versions are obtained by left-time averages of the retained control
history, as in the actual-law compactness argument. In particular the
baseline barycenter is deterministic even if the pair coupling q_t
depends on the actual path.

The barycenters are bounded L-infinity equivalence classes. Jointly
measurable representatives can be constructed from their integrals
against a countable L1(m) test family, or as Radon--Nikodym densities of
the corresponding averaged product measures. Evenness and the interval
constraints survive; no unjustified pointwise evaluation on weak-star
equivalence classes is needed.

## 2. Correlated pairs do not spoil the square constraint

On each compact annulus A_R, weak-star convergence in U implies weak
L2(dmu_log) convergence. Hence

    F_R(a,k)=||k-a||_(L2(A_R,dmu_log))^2

is lower semicontinuous jointly in (a,k). For L_n>2 log R the pair
occupation is supported on the closed set F_R<=B. Closed-set Portmanteau,
either pathwise on a convergent representation or after taking expected
occupation, leaves full limiting mass on that set. A countable exhaustion
R increases to infinity gives the global budget for q_t-almost every
pair, almost surely at almost every t.

Because the first marginal of q_t is mu_t,

    k_bar-a_bar=integral (k-a) q_t(da,dk).

Convexity of the squared L2 norm therefore gives the global budget B for
the difference of the barycenters. Independence of a and k is neither
assumed nor needed. This is the most important nontrivial distinction
from replacing the baseline by an arbitrary random state average.

For fixed finite L, use each rational logarithmic window. The same
lower-semicontinuity argument applies. Integrals vary continuously with
the window origin because the integrand is bounded and the logarithmic
boundary strips have vanishing measure; all real window origins follow.
The finite-L passage is precisely what is needed before taking the
outer increasing-window limit.

## 3. Entropy, actual restarts, and dilations retain uniformity

EAD1 explicitly permits k=<b(t,z),c(t,w)>+r with arbitrary measurable
physical-time dependence of both bounded factors, and EAD5 takes no
physical-time derivative of them. Setting b=1 and c=a(t,w) is legitimate.
Conditional averaging of a predictable remainder onto (t,X,V) preserves
the deterministic baseline and decreases its squared budget by Jensen.

At a deterministic restart s, an actual regular conditional law given
the past retains the compensated test identities and the pointwise row
budget for almost every past. The new baseline is the deterministic
function a(s+t,w), despite the changed initial state. The same statement
holds after conditioning on an initially known tag. Thus no Markov
selection, uniqueness, or conditional independence has been added.

After velocity dilation r and the corresponding kinetic time change,
the baseline is a(s+r^sigma t,rw). The logarithmic measure is dilation
invariant, while its Hilbert rank-one bound stays at most Lambda.
The normalized restart begins in the fixed compact comparison box.
Therefore the EAD entropy constant and resulting occupation modulus
are uniform in s,r, the baseline's temporal oscillation, and the actual
past. These are exactly the uniformities RGL's density-point
communication argument uses. No time modulus is needed.

## 4. Inhomogeneous additive baseline really has a phase density

At fixed cutoff delta, construct an independent-increment velocity noise
from the deterministic intensity

    a(r,w)1_(|w|<delta)|w|^(-d-sigma)dw dr.

This is possible by the compensated Poisson construction, and is
independent of the finite proposal process. For reflected transport,
the Fourier exponent of its joint integrated-position/velocity increment
on a deterministic interval [s,t] is

    integral_s^t psi_r(eta-(t-r)xi)dr.

Uniform lower ellipticity gives

    psi_r(q)>=c lambda |q|^sigma-C lambda delta^(-sigma)

for almost every r. With h=t-s>0, compactness and homogeneity give

    integral_s^t |eta-(t-r)xi|^sigma dr
        >=c_sigma h (|eta|^sigma+h^sigma|xi|^sigma).

The only possible zero of the unit-normalized integral would require
eta-u xi=0 on the whole nontrivial u interval, hence eta=xi=0.
The characteristic function and every polynomial multiple are therefore
integrable. Fourier inversion supplies a smooth phase density at every
positive age. There is no assertion of smoothness in physical time, and
no uniform bound as delta tends to zero.

Condition on the independent finite proposal skeleton. Its final
proposal before a deterministic t occurs strictly before t almost surely.
The subsequent additive increment is independent of the preceding
state, with the positive-age density just established, even when the
baseline depends measurably on absolute time. Convolution with the
affinely transported preceding law gives a conditional phase density.
Averaging over skeletons preserves absolute continuity. This last-segment
argument already suffices; the stated piecewise-translation induction is
also valid. Tonelli then pays every spacetime Lebesgue-null exceptional
base set used by the classical equation/source bound.

No generic rough-kernel endpoint density assertion is imported: only the
deliberately truncated finite-interlacing law has this property.

## 5. Reverse-time sign and coefficient pullback

For an original classical equation

    partial_tau u+v.grad_x u=L_(k(tau))u+h,

set U_j(t,z)=u_n(-epsilon_j-t,z). Its actual generator must have transport
-v and coefficient k_n(-epsilon_j-t,z,w). Then

    (partial_t-v.grad_x+L_(k_n(-epsilon_j-t)))U_j
        =-h_n(-epsilon_j-t,z).

The corresponding baseline is a_n(-epsilon_j-t,w). The pre-amendment
notation in RTB4 could be read as a_n(t,w) in the old clock; I requested
an explicit clarification. The frozen RTB and ROR versions above now
write the pullback, the reflected transport, and the minus sign on h.
The time map is deterministic and preserves null sets. The row
constraint, bounded factor norm, and measurability are unchanged.

## 6. Closure and exact limitation

The enlarged class is closed under the same translations, kinetic
dilations, and reverse-time pullbacks used in the sharp-profile
construction. ROR's cutoff replaces only small increments by the
pulled-back deterministic baseline, decreasing the row budget. Pair
relaxation retains a deterministic baseline in each sharp law and in
the final increasing-window limit. Subtracting LSP's deterministic
testing channel from BOTH k and a leaves their difference unchanged.
The same limiting law therefore carries both the immutable label and
the EAD-compatible global budget, and RGL excludes it.

All this remains a proper-class result. B is fixed before the
existential long window L_* is chosen. Taking the crude unrestricted
bound proportional to L_* does not close that quantifier loop.
A baseline depending on x or v would produce a random first marginal
along actual paths; RTB's determinism argument would then fail and the
rank-one EAD application would not follow. Neither enlargement is
certified by this audit.

ISSUES: The elapsed-time coefficient notation was clarified in the
frozen source. No remaining material gap found in the audited extension.

MOST_FRAGILE_STEP_RECONSTRUCTED: The deterministic first-marginal
constraint, joint-pair Jensen estimate, and nonautonomous additive
phase-density/null-set passage, as detailed above.

