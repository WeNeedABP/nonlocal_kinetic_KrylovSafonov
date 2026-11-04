# One terminal posterior controls arbitrary short kinetic continuations

Date: 2026-11-04. Author: `/root/communication2`.
Status: complete auxiliary candidate; independent reconstruction requested.
Abbreviation: SCT. This extends CGT/CTE to arbitrary stopping births and
honest changes of the future physical law. The terminal test is one fixed
smoothed posterior. Its sharp-profile martingale property is NOT asserted
under the new law, and no incoming overlap is proved.

## SCT1. The actual terminal observation and the new continuation

Fix `d>=1`, `0<sigma<2`, a deterministic terminal time tau, and
`0<h_0<=tau`. Put

    ell=h_0^((1+sigma)/sigma).                           (SCT1)

Let P carry an actual kinetic law on `[0,tau]`, with `X'=V`, no
continuous velocity martingale, zero symmetric-truncation velocity
drift, and predictable even jump multiplier bounded above by Lambda
against `nu(dw)=|w|^(-d-sigma)dw`. A lower bound is not used in this
lemma. Let `I in {0,1}` belong to its initial filtration. Use the usual
right-continuous completed filtration of this ACTUAL law.

Let g_r be the centered Gaussian density with covariance `r^2 Id`, and
define the actual terminal tagged densities, posterior, and risk by

    p_i(y)=E_P[1_(I=i) g_(2ell)(y-X_tau)],
    b(y)=p_1(y)/(p_0(y)+p_1(y)),
    r=integral p_0(y)p_1(y)/(p_0(y)+p_1(y))dy.            (SCT2)

The denominator is strictly positive. Set the ONE common deterministic
terminal test

    F(x)=integral b(x+y)g_ell(y)dy,       0<=F<=1.        (SCT3)

Now let rho be ANY actual stopping time taking values in
`[tau-h_0,tau]`. On a new space or a causal enlargement, retain the
same law of the stopped prefix, including I, rho, X_rho, and V_rho.
Attach ANY honestly constructed kinetic continuation until tau which
starts at this same phase, retains I, and in its own filtration has
`X_tilde'=V_tilde`, zero symmetric drift, no continuous velocity
martingale, and an even predictable row bounded above by one fixed
`Lambda_tilde`. Write Q for this new full law. The continuation may
depend on the incoming history and I, and may use arbitrary admissible
future feedback. Its existence and those actual characteristics are
hypotheses; a formal new kernel is not declared a process.

Then, uniformly over rho and every such continuation,

    E_Q |F(X_tilde_tau)-I|
       <= min{1, inf_(K>=1)[C_0 exp(K^2/2) r+C_1 K^(-sigma)]}
       =: eta(r).                                      (SCT4)

Constants depend only on the two upper row bounds, d, and sigma.
For small positive r,

    eta(r)<=C [log(e/r)]^(-sigma/2),       eta(0)=0.       (SCT5)

The same old posterior b is used for EVERY stopping birth and new
continuation. No new-posterior optimality or overlap is assumed.

## SCT2. Both laws have honest conditional ballistic-tail bounds

Let

    Y_rho=X_rho+(tau-rho)V_rho.

The conditional stable maximum estimate at a stopping time gives, on
the actual original future,

    P(|X_tau-Y_rho|>K ell | F_rho)<=C K^(-sigma).         (SCT6)

To check the random-horizon point directly, use

    |X_tau-Y_rho|
       <=h_0 sup_(rho<=s<=tau)|V_s-V_rho|.

Split future velocity marks at a fixed multiple of
`K h_0^(1/sigma)`. Their large-mark probability is bounded by
`C h_0(K h_0^(1/sigma))^(-sigma)`. The compensated small-mark bracket
is bounded by `C h_0(K h_0^(1/sigma))^(2-sigma)`; conditional Doob
and the squared threshold give the same tail order. Evenness removes
the finite-annulus drift. Localization and monotone limits cover the
full tail for sigma<=1 without a first moment. The remaining random
duration is F_rho-measurable and at most h_0; no future event is included
in the incoming sigma field.

Exactly the same argument on the NEW actual continuation gives

    Q(|X_tilde_tau-Y_rho|>K ell | incoming prefix)
                                            <=C K^(-sigma). (SCT7)

These are statements about their respective actual laws. Their future
noises need not be coupled, and neither future is conditioned on a
success event. Only the incoming prefix distribution is shared.

Choose a structural K_* so the good event in SCT6 has conditional
probability at least one half. The Gaussian lower translation formula
then gives

    E_P[g_(2ell)(y-X_tau)|F_rho]
                        >=c_* g_(sqrt(2)ell)(y-Y_rho),  (SCT8)

where one may take
`c_*=2^(-1-d/2) exp(-K_*^2/4)`. The tag is F_rho-measurable, so this
inequality remains valid after multiplication by either tag indicator.
This is the stopping-time version of CGT's chronological comparison.

## SCT3. Defective domination of the new tagged observation

Let q_i be the density under Q of
`1_(I=i)` observed at `X_tilde_tau+ell G`. Decompose it by the actual
new event `|X_tilde_tau-Y_rho|<=K ell`:

    q_i=q_i^good+q_i^bad,
    sum_i integral q_i^bad <=C K^(-sigma).               (SCT9)

For a displacement B with `|B|<=K ell`, the Gaussian upper formula is

    g_ell(y-Y_rho-B)
       <=2^(d/2) exp(K^2/2) g_(sqrt(2)ell)(y-Y_rho).     (SCT10)

Integrate this pointwise inequality on the new good event, and then
drop that event on its nonnegative right side. The incoming law agrees
with P, so SCT8 proves the TAGWISE density domination

    q_i^good(y)<=A_K p_i(y),
    A_K=c_*^(-1)2^(d/2) exp(K^2/2).                    (SCT11)

Thus, for arbitrary Borel losses `0<=l_i(y)<=1`,

    sum_i integral l_i q_i
       <=A_K sum_i integral l_i p_i+C K^(-sigma).       (SCT12)

The bad part is explicitly paid. The proof never transfers the original
Gaussian posterior to an uncharged convolved population.

Take `l_i(y)=|b(y)-i|`. Its actual old expectation is exactly `2r`.
Since I is binary, averaging a value in [0,1] commutes with its absolute
wrong-label loss. Consequently

    E_Q|F(X_tilde_tau)-I|
      =E_Q|b(X_tilde_tau+ell G)-I|
      <=2A_K r+C K^(-sigma).                            (SCT13)

This proves SCT4. Taking `K^2=log(1/r)` for small r makes the first
error C sqrt(r), which is absorbed by SCT5. For r=0, let K increase
to infinity. The new Gaussian observation's own Bayes risk is also
bounded by SCT4, by using b as a competitor; equality of old and new
optimal posteriors is not claimed.

## SCT4. Stopping-time purity for one reference test and random entropy strips

For a fixed deterministic additive reference a, let

    u^a(t,x,v)=E_a F(x+(tau-t)v+B^a_(t,tau)).            (SCT14)

Attach that reference after rho as the new continuation. The new
conditional expectation of F is exactly `u^a(rho,Z_rho)`.
Conditional binary linearity and SCT4 therefore give

    sup_(rho stopping, tau-h_0<=rho<=tau)
       E_P|u^a(rho,Z_rho)-I| <=eta(r).                  (SCT15)

This strengthens CTE's supremum over deterministic-time expectations.
All constants are uniform over the admitted deterministic references.
For one fixed reference, u^a(t,Z_t) is cadlag. Stopping at its first
wrong-label excursion above epsilon yields

    P(sup_(tau-h_0<=t<=tau)|u^a(t,Z_t)-I|>epsilon)
                                      <=min(1,eta(r)/epsilon),

    E_P sup_(tau-h_0<=t<=tau)|u^a(t,Z_t)-I|
                    <=eta(r)[1+log(1/eta(r))].          (SCT16)

Use the value zero when eta=0 and the bound one when eta=1. The
supremum here is over physical time for ONE fixed a. There is no
uncontrolled supremum over a family of reference functions.

The exact immutable-label entropy identity also holds between any
stopping times `tau-h_0<=rho_0<=rho_1<=tau`. Let phi_i^delta be CTE's
convex logarithm, and define the pathwise heat density

    H_loc(t)=integral [phi_I(u^a_w)-phi_I(u^a)
                         -phi_I'(u^a)(u^a_w-u^a)]k_t(w)nu(dw).

The finite smooth-test bounds in CTE21 justify stopped Ito and give

    E_P int_(rho_0)^(rho_1)
       [-phi_I'(u^a)(L_k-L_a)u^a-H_loc(t)]dt
      =E_P phi_I(u^a(rho_0,Z_(rho_0)))
          -E_P phi_I(u^a(rho_1,Z_(rho_1))).              (SCT17)

The expectation of this signed stopped integral has absolute value at
most `delta+eta(r) log((1+delta)/delta)`, by SCT15 and CTE's endpoint
chord. Heat remains inside the exact signed expression. In particular
SCT17 is not an integral of the deterministic-time averaged density
over random bounds without its actual indicators, and it is not an
absolute generator-work estimate.

## SCT5. Prefix reweighting and the exact scale limitation

An explicitly reweighted prefix can also be used. If its density
relative to the original stopped prefix is H, with
`0<=H<=L` and `E_P H=1`, then SCT11 has `L A_K` in place of A_K and
SCT4 has `C_0 L exp(K^2/2)r` in place of its first term. To see this,
multiply SCT8 by the F_rho-measurable H before taking expectations;
its weighted old terminal density is bounded by L p_i. The new tail
bound still costs its own probability C K^(-sigma).

Thus conditioning on a rare source event is not free. Its normalization
can introduce `L=1/P(event)`. This corollary records that charge rather
than identifying a selected cohort with the ordinary incoming law.

Under GRB or UCT, select tau using the OWN-law terminal Gaussian risk
exactly as in CTE. The resulting SCT error tends to zero as h_0 tends
to zero, uniformly for alpha sufficiently small in the admitted range.
The order remains: choose h_0 first, then take alpha sufficiently small;
fixed h_0 does not by itself make r vanish with alpha.

SCT pays a genuine change of the short future law for the SINGLE
terminal test F. Any number of causal interventions inside that strip
is covered if the final constructed continuation still has the stated
upper stable bound and drift convention. The proof does not iterate
errors per intervention. It also does not prove that such interventions
create incoming cross-color overlap, or that arbitrary macroscopic
velocity resets retain that same upper bound.

There is no terminal sharp-U comparison here, and no permission to
apply F's fidelity at a different unobserved terminal time or on an
unpaid source cohort. The information remains located at the one fixed
terminal observation and the same actual incoming law.

## Exact dependencies and novelty boundary

* CGT, `defect_chronological_gaussian_outgoing_trace.md`, frozen
  `0e11029ab85935b3b8cc5f8e5ab319a01b6ae4ba`: conditional actual
  Gaussian lower comparison and binary absolute-loss transfer.
* CTE, `defect_chronological_terminal_entropy_excision.md`, frozen
  `b5aaf6ee0ede260003cdbc462d053ac17ff187f6`: the one terminal
  posterior, deterministic additive continuations, full stable tail,
  logarithmic modulus and exact entropy heat convention.
* The CTE independent audit is
  `comm_audit_chronological_terminal_entropy_excision.md`, frozen
  `757e90143d123f5e06de7a2032813c2476b95f8b`.

The extension here is to actual stopping births, arbitrary admissible
new continuations on a retained stopped-prefix law, and the resulting
optional/maximal and stopped-entropy consequences. No classical
regularity result is imported for the new coefficient or its test.
