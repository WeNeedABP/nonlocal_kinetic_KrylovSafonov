# Independent audit of the segment source, its clock, and radius selection

Date: 2026-11-09 UTC. Auditor: `/root/cohort_decoder`.

Verdict: **NO_GAP_FOUND in the stated auxiliary scope** of the three
frozen candidates below. The audit does not establish a bound for the
remaining copied coefficient covariance, a normalized tensor telescope,
or the unrestricted target.

## 1. Frozen scope and independently read inputs

The following three complete candidate files were read and their local
Git blob hashes checked before this reconstruction:

| Label | File in `../notes/` | Frozen Git blob |
|---|---|---|
| SSR | `actual_segment_tensor_source_and_aligned_clock.md` | `8f47f6ada11c42eeccc6981fd85bf13532666ea2` |
| SLC | `segment_source_finite_positive_log_clock.md` | `6f839e31065f19a7f1d23f904088410ed41dde6e` |
| DRS | `dyadic_segment_radius_selection_and_regularized_pressure.md` | `c4820fec4f07e483e4896b82d268cd71a911dd2a` |

I also reread the complete JSF
`exact_positive_jump_segment_flux.md`
(`e0188708ab2e323db9494e2faa0de5e1eea961cf`), CAP
`copy_aligned_positive_age_kernel_clock_and_transfer.md`
(`8d7628339d889c1fb8b759d78be4474338b9de7e`), and RTC
`raw_tsc_cohort_decoder_and_copy_current_gate.md`
(`63823e2abd360d50e506a018ab3124928fd72626`).

This is a separate pass over the three new candidates. I previously
supplied CAP's diagonal-martingale observation and authored RTC. The
present audit independently recomputes SSR's radial Jacobian and variable
compensator, SLC's source square, and DRS's selection signs and estimates;
it is not a new independent audit of RTC or CAP themselves.

## 2. Exact segment source and its normalization

For `z=r e`, putting `z=theta w` in the positive segment formula gives
the scalar trace density

    r^(2-d-sigma) int_(r/R)^1
           (1-theta) theta^(sigma-2) k(z/theta) dtheta.

The substitution `q=r/theta`, including its Jacobian, converts this to

    B_R(z)=r^(1-d) int_r^R (q-r)q^(-1-sigma)k(qe)dq.

The matrix density is `(e tensor e)B_R`. In polar coordinates the factors
`r^(1-d)` and `r^(d-1)` cancel. Reversing the nonnegative integrals then
gives

    int B_R dz
      =int_S int_0^R q^(-1-sigma)k(qe)
                              [int_0^q(q-r)dr]dq de
      =(1/2)int_S int_0^R q^(1-sigma)k(qe)dq de.

This checks both SSR3's sphere factor and its `R^(2-sigma)` scaling,
including `d=1` with the two-point sphere convention.

For `0<r<R`,

    r^(d+sigma)B_R(z)
       <=Lambda int_r^R(q-r)dq
       =Lambda(R-r)^2/2.

Thus `c_R=(lambda/Lambda)R^(-2)B_R <=lambda nu/2<=K/2`.
Its rate is finite for every fixed positive radius and lies between the
two constants in SSR6. In particular its upper rate is exactly

    abar_R=lambda |S^(d-1)| R^(-sigma)/[2(2-sigma)].

The construction thins actual jumps of increment `z`; it does not turn
the original increment `w` into a fractional jump after the fact. This
distinction is legitimate because the derived density `c_R(z)` is
dominated pointwise by the actual original row at `z`. The true receiver
law is therefore exactly `(lambda/Lambda)R^(-2) tr J_R`. Retaining the
actual mark direction gives the full matrix statement, without an
inference about a direction from a copied endpoint.

The incoming partner remains the actual rate-weighted population
`E[a_R delta_Z]`. It is generally not `abar_R mu`. Equality of its tagged
mass and spatial projection with those of its POST partner holds
because the selected physical jump preserves `X` and `I`; equality with
the ordinary tagged mass is not needed or claimed.

## 3. Positive variable-compensator weight and the full source

On a fixed diagonal `t+tau=L`, SSR's weight is

    W_t^L=1+abar_R^(-1) int_0^t f(L-s)(dN_R-a_R ds).

Its pathwise lower bound follows from `a_R<=abar_R` and
`int f<=1-vartheta`. The compensated count is a square-integrable
martingale on each finite horizon, also in the filtration retaining the
initial tag. Consequently `E[W|I]=1`, and its bracket gives

    E|W-1|^2
       =abar_R^(-2)E int_0^t f(L-s)^2 a_R(s)ds
       <=abar_R^(-1)||f||_2^2.

Pushforward to the tagged phase variable, followed by a common
independent observation, proves SSR15 with the stated full-mass TV
convention. No independence of the count and the future endpoint enters
this argument.

The product formula must retain simultaneous jumps. At a source event
the jump of `W` is `f(tau)/abar_R`, so its product cross term evaluates the
test at the true POSTvelocity. The compensation part evaluates at the
incoming velocity. Their difference is precisely SSR16. Spatial tests
make this difference zero; full-phase tests generally do not. The rest
of the generator is the **W-weighted original row**. Using the separate
diagonal tilted row and also adding SSR16 would count the source twice;
none of the three candidates does that.

The diagonal likelihood formula SSR18 follows from the same product
calculation. Its extra finite mark density is even, so it adds no
symmetric-truncation drift. This verifies its limited change-of-law
claim. A profile budget under that tilted law would require its own
argument; the candidates instead prove the needed weighted budget by
true POSTsource conditioning.

At each fixed radius, the source has bounded marks and bounded finite
intensity. The actual weighted local-moment/output-cutoff construction
used in CAP applies before any positive copy floor is removed. The
radius is fixed at this step. An alternative check of moment uniformity
for `R<=1` is the diagonal tilt: its stable upper constant is uniformly
bounded since `abar_R>=abar_1` and `W>=vartheta`. This observation does
not substitute a tilted-law profile estimate for the true-source proof.

## 4. Native fidelity uses the true receiving deficit

SSR23 pairs the even source against the corrected nonnegative RTC own
deficit. The incoming term is bounded by `D` because `a_R/abar_R<=1`.
The raw field's second difference is bounded by its **full original**
absolute-curvature integral, with coefficient `C/abar_R=C R^sigma`.
For the correction, `|delta_z^2 q|<=C q |z|^2` on `|z|<=1`, and

    abar_R^(-1) int |z|^2 c_R(z)dz <=C R^2.

These give precisely the three terms in SSR23. Compensation then gives
SSR24 with constants uniform over `0<R<=1`.

For the weighted future estimate, use

    W<=1+abar_R^(-1)||f||_infinity N_R((0,t]).

After each genuine source time, RTC4 pays the conditional cumulative
future curvature by that event's POSTdeficit and its conditional
Lyapunov moment. Only after that conditioning is the sum over source
times compensated. This checks SSR25; no future count is treated as
predictable, and no pointwise curvature bound at the receiving birth is
assumed. The same argument at a prescribed terminal time, using the
conditional Lyapunov bound, gives uniform weighted phase tightness.
The stable-upper conditional tail after a bounded mark gives SSR26.
The common receiving-average decoder then has SSR27's two competing
costs, `M^sigma alpha` and `M^(-sigma)`.

These are fixed-horizon raw TSC statements. Its structural interval is
the controlled one stated in SSR Section 6, not the original MRP
martingale row. The notes preserve this distinction.

## 5. Exact source square and logarithmic direction

For arbitrary positive colored subpopulations `q`, direct expansion
gives

    int(2b q_1-b^2 q)=int q_1-Err_q(b).

Applying it to `g-m`, the first term vanishes tag by tag, even if their
tag fractions differ from the ordinary law. Thus

    S=f[Err_m(b_rho)-Err_g(b_rho)].

Since `m_i<=p_i` and `rho_i>=vartheta p_i`, the incoming square is at
most `r_rho/vartheta`; the outgoing square is nonnegative. This verifies
SLC6--7 and DRS9 without a Markov or commuting-channel hypothesis.

Along `t=L-tau`, `d/dtau=-D`. With fixed tag masses
`r=pi_1-E`, so the two signs cancel:

    d_tau r=D E=T+S.

The derivative of `log(r+eta)` and the pressure inequalities therefore
have the signs stated in SLC9 and DRS10--12. The finite clock only pays
the positive source contribution; it supplies no upper bound for the
remaining original-row current.

Finally,

    |(I-b)^2-(F-b)^2|<=2|I-F|

holds for all `I in {0,1}` and `F,b in [0,1]`. The incoming and POST
versions in SLC12 are integrated at their respective true physical
phases before taking the copy. SSR23--24 and the ordinary deficit pay
both. Integration against `f(tau)` and division by `r+eta>=eta` gives
SLC13. On diagonal strips the change of variables has unit Jacobian;
enlarging to the full finite physical interval justifies the stated
bound. No long-history estimate is silently obtained from `C_T`.

## 6. Radius-selection measure and all current faces

At an interface `tau_j`, the lower-copy value is `rho_j` and the
upper-copy value is `rho_(j-1)`. The distributional `partial_tau` jump
is upper minus lower. Therefore `D=partial_t-partial_tau` has the
selection source `rho_j-rho_(j-1)`, as in DRS3.

Let `q=2^(-sigma/2)`. Summing the two TV errors from the common ordinary
law gives

    sum_(j>=1)(R_j^(sigma/2)+R_(j-1)^(sigma/2))
       =R_*^(sigma/2)(1+q)/(1-q).

This checks DRS4 exactly. Independent thinning marks for countably many
fixed finite channels can be placed on one product space; no joint
finite aggregate intensity is being claimed. For every positive copy
floor only finitely many bands are used.

Summing the fixed-band spatial information identities retains the
nonlinear finite information jump at each interface. It gives

    W_ad=B_w(E_ad)-sum_j int w(E_j-E_(j-1))dt.

This is DRS6 with the correct sign. The perspective
`q_1^2/(q_0+q_1)` has coordinate derivatives `-b^2` and `2b-b^2`, both
of absolute value at most one. Thus its finite information jump is
bounded by the tagged TV jump, with no differentiability of the
conditional coefficient required.

Each of the four exterior faces contributes at most
`C_f R_*^(sigma/2)/a`, and the selection sum contributes at most
`(T-t_*)C_f C_sigma R_*^(sigma/2)`. This is DRS7. It concerns complete
signed currents. The proof would not give the same bound for their
positive parts or absolute integrands.

At zero copy, the adaptive population's TV distance from the ordinary
one tends to zero. Ordinary approximate-identity information convergence
therefore pays the lower face without assuming a physical Lebesgue
density. Bounded information and the summable interface series justify
the remaining face limits. The fixed-radius flux cutoffs were already
removed before this limit.

For logarithmic pressure, the actual jump as tau increases is
`log(r_(j-1)+eta)-log(r_j+eta)`. Its magnitude is bounded by the TV
error divided by `eta`. Summing the diagonal derivatives and these
finite jumps gives DRS12 after subtracting their absolute bound. A
linearized perspective derivative at one side would not be the correct
jump; the candidate explicitly avoids that replacement.

## 7. Native endpoints and order of limits

The uniform coarse lower bound can be verified even without a new
weighted moment estimate: `rho_i>=vartheta mu_i`, and the binary Bayes
risk `q_0 q_1/(q_0+q_1)` is increasing in each colored mass. Ordinary
uniform tightness leaves positive mass of both tags in one compact set;
strict positivity of the unit joint kinetic-copy kernel gives ordinary
risk bounded below, hence weighted risk bounded below by its
`vartheta` multiple. This verifies DRS13 uniformly in the radii.

At the fine face, use the bounded continuous clipped raw field as an
ordinary phase predictor. For each fixed alpha its copy error tends to
zero by dominated convergence. The varying physical interval
`[2-epsilon,3-epsilon]` is contained in one fixed finite interval, so the
same domination proves convergence after integrating terminal times.
Its ordinary own error costs `C alpha`. The adaptive population differs
by `C_f R_j^(sigma/2)`, which tends to zero on the selected fine bands.
Choosing a positive noninterface epsilon sufficiently small proves
DRS14. No algebraic relation between that epsilon and alpha is inferred.

With `eta=alpha^theta_0` and `R_*=alpha^p`, the total regularized
selection allowance is

    C alpha^(p sigma/2-theta_0).

It tends to zero under DRS15. Jensen on the fine logarithm, with the
coarse bound retained at the earlier physical strip, yields DRS16.
At every chosen positive epsilon only finitely many radii occur and
their true currents are defined first. The sharp-family realization
precedes this selection. The subsequent raw-insertion cost is
`C alpha/eta`, using the uniform true weighted curvature budget at
each fixed copy horizon and Tonelli. This checks the exact native limit
order, including the actual two endpoint strips.

For the suggested partition `tau_j=H 2^(-j sigma)`, the identity for
`R_j` holds at each band's upper endpoint. Within the band its ratio to
the instantaneous velocity observation scale stays between the two
corresponding fixed factors (a factor of at most two apart). No smoother
radius dependence is used.

## 8. Scope of the successful audit

The three candidates establish a genuine positive source interpretation
of the finite segment tensor, a finite positive normalized source clock,
and a summable payment for deterministic dyadic radius-selection faces.
The incoming covariance partner, POSTreceiver, original weighted row,
all physical/copy faces, and native limit order are retained.

They do not control `R^(sigma-2)J_R`, the complementary large-jump
operator, or the positive copied coefficient covariance. In particular,
closeness of positive weighted populations to the ordinary law is not a
variation estimate for normalized tensors. The stated remaining gate is
therefore real and unchanged; this audit supplies no resolution of the
unrestricted mathematical problem.
