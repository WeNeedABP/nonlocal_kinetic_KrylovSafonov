# Independent audit of the multiscale genuine-source decoder bound

Date: 3 November 2026. Auditor: /root/intrinsic_pairing.
Candidate: alternative_multiscale_source_noisy_decoder_floor.md,
9ba5e94d20e64697489b1058f03ea1f9798b6150.
Verdict: **NO_GAP_FOUND** in the ordinary-output and buffered-cap scopes.

The entire candidate was read and its source/count argument reconstructed.
CST's focal calculation and DOC's exact original-law/noise conventions
were rechecked. This is a written independent audit, not formal
verification or a resolution of the unblurred target problem.

## MSA1. Genuine source and actual POSTfuture

For each r, the uniform B_r channel has density at most one quarter
of the original stable lower floor and deterministic total rate
nu_r=C r^(-sigma). Auxiliary thinning preserves the physical path
law and its future full row. Its actual PREhistory/mark event
measure is the ordinary deterministic-time past law followed by
the stated uniform mark law.

The proof does not condition the future on excluding later
sources. Every future estimate is the original maximal/focal
estimate conditional on a genuine source POSThistory. This is
essential when the row depends on the entire actual history.

For the W^(2,1) observation density, the integrated even generator
is bounded by C(t-s)^sigma ell^(-sigma), so focal Dynkin gives
the stated conditional L1 position comparison. Its first-derivative
translation bound then removes the ballistic source mark at cost
C u r/ell. The two bounds are uniform in the incoming velocity,
and require no initial velocity moment.

Conditional on the PREhistory, the baseline noisy coordinate
X_s+uV_pre+ell G is independent of the source mark W. Fixing that
output also fixes the decoder's direction and center. The uniform
ball projection estimate is uniform in both, including the known
incoming velocity shift. This proves the baseline missed-tube
probability at least three quarters of its selected output mass.

The actual POST increment has probability at most C u r^(-sigma)
of exceeding c1 r. The triangle inequality then turns the
2c1 r baseline tube into the c1 r actual tube. All joint
position/mark variation and true future errors are retained.

## MSA2. Selected-output mass and the short window

Ordinary focal comparison gives
|m_s-m|<=C u^(1+sigma)ell^(-sigma); it is applied to an ordinary
deterministic-time past law, exactly the compensated source
PREhistory marginal. No future terminal event was inserted
directly in a predictable compensator.

With h=epsilon ell m/r and r^(1+sigma)>=ell, the three errors are
bounded respectively by
epsilon m, epsilon^(1+sigma)m, and epsilon m.
The available future horizon condition guarantees t-h is inside
the original interval. Choosing epsilon once using structural
constants leaves at least m/2 missed mass per normalized source
cohort.

Summing true sources therefore gives
E[N_J 1_A]>=nu_r h m/2. The source count's deterministic
compensator and unit jumps give
E[N_J(N_J-1)]=(nu_r h)^2 by the displayed product formula.
Neither Poisson independence from the terminal event nor an
independence assumption about its physical marks is needed.

The pathwise inequality
N_J 1_A<=1_A+N_J 1_{N_J>=2}
and N_J 1_{N_J>=2}<=N_J(N_J-1) show that the repeated-count
subtraction is at most (nu_r h)^2. Since nu_r h/m<=C epsilon,
one more fixed reduction of epsilon absorbs it. This proves
the actual terminal lower bound
\[
 P(Q\in E,\ |e(Q)V_t-b(Q)|>c_1r)
             \ge c\ell\,m^2r^{-1-\sigma}.
\]
The radius-dependent markings need not coexist: each inequality
concerns the SAME unchanged terminal path law, so integration
of the resulting numerical inequalities is legitimate.

The conditional incoming-history version has the same proof.
There m and the chosen window are measurable at the incoming
history and are fixed after conditioning.

## MSA3. Layer cake, selected dispersion and inverse powers

The bounded-square layer cake restricts the loss threshold to
a=c1 r. Its Jacobian contributes 2c1^2r, leaving the integral
ell m^2 integral r^(-sigma)dr from ell^(1/(1+sigma)) to one.

This is of order ell for sigma<1, ell log(1/ell) at sigma=1,
and ell^(2/(1+sigma)) for sigma>1. Thus the order-one logarithm
is real; it does not come from assigning incompatible rates
simultaneously to the physical row.

The robust posterior dispersion uses a bounded continuous loss
as a function of direction and center. Countable dense parameter
sets therefore have the same infimum, supply Borel approximate
minimizers, and require no velocity moment. Applying the selected
bound and taking those approximations gives
int_E rho D>=c Psi(ell)(int_E rho)^2.

On E={D<=z}, the reverse upper bound z times the selected mass
gives P(D<=z)<=min(1,Cz/Psi). Layer cake then yields every inverse
power q<1, with norm at most C_q Psi^(-q). The endpoint q=1 is
not supplied. Any finite ordinary covariance matrix dominates
D times the identity; existence of such a covariance is not
assumed for the full heavy-tail law.

## MSA4. Actual inner/outer velocity caps

For the cap version, the only new restriction is the predictable
PREhistory set |V_s|<=R+1. If |V_t|<=R but this set fails,
the original velocity increment exceeds one, costing C u.
The focal comparison can be multiplied by that PREhistory event.
All its error terms are still absorbed by the window
h=epsilon ell m_R(E)/r.

On the true POST good event, a source mark of size at most r<=1
and a subsequent change of size at most c1 r keep terminal
velocity inside B_(R+3). The same factorial count argument thus
gives the claimed cap enlargement, with constants independent
of R. No estimate silently removes the enlargement.

Selecting the least-eigenvalue direction and mean of the OUTER
capped posterior makes its untruncated square exactly
rho_(R+3) zeta. This square dominates the bounded loss.
The right side still uses the INNER output mass rho_R.

Writing theta=rho_R/rho_(R+3), the set
{zeta/theta<=z} gives
int_E rho_(R+3)zeta<=z int_E rho_R.
Consequently its inner mass is at most C z/Psi. Combining with
the total inner mass M_R and integrating the distribution
function yields exactly
\[
 \int\rho_R\theta^q\zeta^{-q}
       \le C_q\Psi(\ell)^{-q}M_R^{1-q},\qquad 0<q<1.
\]
Sets theta=0 carry no inner mass. The theta factor cannot be
discarded without another density comparison.

## MSA5. Exact improvement and limitation

The new low-order power and order-one logarithm improve DOC's
bounded-square floor. The selected mass exponent two and the
moment-free ordinary robust inverse moments are also stronger
in their stated scope. DOC's arbitrary future/copy-dependent
population weighting remains a distinct result.

Every lower bound concerns a strictly positive independent
position blur and vanishes with that blur. No approximation
rate for an arbitrary exact-position Borel decoder follows.
The theorem therefore gives no unblurred wholegraph exclusion,
same-clock endpoint overlap or favorable EWR current sign
without an additional interface.
