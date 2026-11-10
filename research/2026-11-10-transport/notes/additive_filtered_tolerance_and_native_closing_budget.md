# Additive filtered tolerance and its exact native closing-budget tradeoff

Date: 2026-11-10 UTC. Authors: /root and /root/old_prior_current.
Abbreviation: **AFT**.
Status: auxiliary controlled-error and conditional-current extension;
independent audit requested. No communication conclusion is claimed.

A small additive tolerance can prevent a harmless small-amplitude velocity
profile from being overfiltered at a specified rate. Its cost must be measured
against the ORIGINAL normalized spatial exponent alpha. The resulting
fine-budget loss can still fit GAC's reciprocal-amplification criterion.
This note proves that bookkeeping on the actual changed law, retaining
the entire new filtered sender.

## 1. Add an explicit forcing budget to the adaptive tolerance

Keep CAV/NPC's fixed bounded receiver B_R, actual even RRP base, admissible
fixed original product birth, and true-exit convention. R is fixed before
alpha decreases. Let M>=1 be finite and choose epsilon_alpha>=0. Set

    delta(t,x,v)=[c A_W(t,x,v)+epsilon_alpha]/M,
                    0<c<c_lambda/4.                       (AFT1)

Use PFA's same CLOSED raw fold branch and either its normalized filter
or its unnormalized version. Record the full rate-M proposal clock,
including null proposals.

The exact raw identity gives

    JH+J|Delta W| <=2c A_W+2epsilon_alpha.

Consequently the actual folded clock has

    dK >=c_1 A_W dt+J|Delta W|dt,       c_1>0,
    dH=dM^H-dK+
              [h_j+eta_alpha(t)+2epsilon_alpha]dt.         (AFT2)

The bounded-receiver driver and true-overshoot estimates remain uniform
in M and epsilon_alpha; they use only the receiver ball and even base
upper bound. Hence, with

    D_alpha=alpha+T epsilon_alpha,                         (AFT3)

the unweighted native work is O(D_alpha)+o_j(1).

The normalized count proof also survives with that SAME budget.
Indeed its additional receiving term is

    P H=H+JH/M
          <=G+(2c/M)A_W+2epsilon_alpha/M.                  (AFT4)

The weighted deterministic forcing is paid by the uniform moments of
N/M. The clipping and bounded-square receiving terms retain their
favorable signs. Thus NPC's entire normalized-count raw/clipped/actual
work and phase-fidelity package holds with alpha replaced by D_alpha.
The initial and terminal overshoot terms remain O(alpha), and are
bounded by O(D_alpha).

NPE's entropy proof uses P G_post<=G+J|Delta W|/M, so it also holds
with D_alpha. Its stable-order drift factor is Phi_sigma(D_alpha).
No likelihood depending exponentially on M has been introduced.

All assertions first fix alpha, M, epsilon_alpha and R, then remove
the classical/inner-cutoff/true-exit errors. A later finite M(alpha)
is permitted by the structural uniformity. An infinite-rate law is
not being constructed.

## 2. Exact accepted-volume improvement and its remaining restrictions

Use native curvature A=A_W and absorb its fixed Levy normalization
into the structural constants of CAV. Away from the fold cusp write
gap=|W_v-1/2|. The actual accepted threshold uses

    delta_eff=min(delta,gap).

CAV's rearrangement therefore yields, when the receiver contains a
symmetric ball B_r(v),

    |accepted receivers in B_r(v)|
       >=c [r^(-sigma)+C max{
              M A/(c A+epsilon_alpha), A/gap
                            }]^(-d/sigma).                (AFT5)

For A=0 use the zero-curvature convention; with positive epsilon_alpha
the displayed fraction is zero. At the exact cusp all receivers are
accepted separately.

The new ratio is

    M A/(c A+epsilon_alpha)
       <=M min{1/c,A/epsilon_alpha}                        (AFT6)

when epsilon_alpha>0. Thus it improves the curvature-adapted cap
at senders with A much smaller than epsilon_alpha. The branch term
A/gap and the interior receiving-ball condition remain mandatory.

Under the same receiver upper/lower density hypotheses as CAV, the
normalized receiving density has cap

    C(rho^*/rho_*) [r^(-sigma)+C max{
                 M A/(c A+epsilon_alpha), A/gap
                                      }]^(d/sigma).        (AFT7)

This is a conditional source statement, not a bound for the phase
occupation. The velocity-boundary exception is unchanged.

The new native budget alone does not prove A/epsilon_alpha tends
to zero on most senders. It supplies only

    E int A dt <=C(alpha+T epsilon_alpha).

If epsilon_alpha dominates alpha, this is O(epsilon_alpha), not
o(epsilon_alpha). A claimed typical-source improvement would need
a stronger estimate. Thus AFT5 is not an unconditional replacement
of CAV's M-dependent cap.

## 3. An exact small-amplitude calibration

In d=sigma=1 use PFA's exact original-PDE field

    W_alpha(t,v)=2alpha^2-alpha^2 a_t cos v,
    a_t=exp[kappa(t-T)].

Here L_1 cos=-kappa cos, and the same native normalization gives
A_W(t,0)=2kappa alpha^2 a_t. For small alpha every receiver lies
on the lower raw branch.

For a uniform receiver on [-1,1], the filter at the incoming
minimum v=0 is EXACTLY

    1-cos y <=2c kappa/M
                      +epsilon_alpha/(M alpha^2 a_t).      (AFT8)

Set epsilon_alpha=alpha L_alpha, with L_alpha tending to infinity.
Because a_t is bounded above and below on the fixed physical horizon,

    M << L_alpha/alpha

makes the whole receiver interval accepted eventually. Its variance
is then the original uniform variance 1/3. Thus the extra tolerance
can remove the earlier amplitude-induced collapse on this specified
range of rates.

If instead M >> L_alpha/alpha, the right side of AFT8 tends to zero,
and the accepted interval has squared radius comparable to
L_alpha/(alpha M). Its normalized variance is consequently comparable
to that same quantity and still tends to zero. Increasing M can
restore collapse.

This is an exact instantaneous-source calibration. It does not prove
mixing of its actual future, and it does not by itself provide a
counterexample to any native communication theorem.

## 4. Flat-core transform and the changed same-law field package

Apply FCG v2 with the same fixed flat-core ground state g_R=1 on B_R.
The filtered potential Jg_R remains nonnegative, independently of
the tolerance. Therefore its exact product-start density still obeys

    D_t^g<=C_(T,R) g_R(V_t),                               (AFT9)

with no M or epsilon_alpha factor. The initial velocity is the
admissible fixed product density eta^g=eta g_R/int eta g_R.

The changed proposal intensity is lambda^g=M Pg_R/g_R>=M and is
not Poisson in general. Use its actual inverse-intensity shots for
one FIXED source age h_0 in (0,1]. Their ordinary/recent weight
W_(h_0)^g is bounded by 1+N/M.

FCG/NPE with AFT3 consequently give, on this exact weighted family,

    phase fidelity                         <=C D_alpha,
    linear spatial theta_r fidelity        <=C D_alpha,
    full actual clipped bracket            <=C D_alpha,
    actual absolute filtered F-jump sum    <=C D_alpha,
    actual full clipped drift variation    <=C D_alpha Phi_sigma(D_alpha).
                                                               (AFT10)

The endpoint velocity moment m=d+sigma>1 remains uniform. The complete
source is the actual P^g-filtered birth minus its recent descendants,
with its true postproposal live field and null/exit records. It has
not become a product source.

## 5. Reprove the Brier reduction on this enlarged law

The current in this section is the NEW actual current. It is not the
old LFB current transferred to another generator.

The flat-core g_R is comparable to the natural Student tail. Peetre's
inequality therefore gives the global lower estimate

    g_R(v+w)/g_R(v)>=c_R <w>^(-m).

Choose the fixed TBC tempering/copy coefficient small enough beneath
this even-base transform. The base-minus-copy sender has a structural
common component a_R(w)>0. Its small-mark upper comparison with a_R
and its bounded full large-mark rate follow from FCG3.

Let P_i be the actual live-field colors of the inverse-intensity
ordinary/recent population, u=P_1/(P_0+P_1), and
phi_0=u^2, phi_1=(1-u)^2. Keep the original birth coordinate revealed.
Write

    H_new = Z_(B,base)+J_(B,filtered)
                         -(1/2)D_(B,common),               (AFT11)

where J_(B,filtered) is the ENTIRE filtered homogeneous Brier sender,

    J_(B,filtered)
       =sum_i int [phi_i(u(y))-phi_i(u(y+tau w))]
                                             dG_i^J(y,w),

where the sender MEASURE is
dG_i^J(y,w)=E[W_(h_0)^g omega_i(F)
             k_tau(y-X-tau V)dy J^g(V,d(V+w))],
with the original observed birth coordinate retained.
The physical filtered kernel occurs once, inside this measure.
No derivative or regularity of the filter is assumed. This sender
includes its own signed covariance and square structure and is
not discarded as a positive error.

For the live-field cross of the BASE, LFB's small-mark comparison
spends at most half the structural common defect and costs C D_alpha
in actual bracket. Its large-mark part costs C sqrt(D_alpha).

For the FILTERED live-field cross no Q<=C a_R bound is used. The
bounded difference |Delta(1-2u)|<=2 and AFT10 give directly

    |integrated filtered live cross|
             <=2 E^g sum_filtered W_(h_0)^g(S-) |Delta F_S|
             <=C D_alpha.                                (AFT12)

The actual clipped BV pairing costs
C D_alpha Phi_sigma(D_alpha). For the fixed-h_0 source,
the complete actual birth color vector is nonnegative and
Y-h_0Y_nu is nonnegative. Positivity and homogeneous concavity
therefore bound the REVERSED source by B/h_0, exactly as in LFB.
This uses the actual P^g postproposal field. There is no age derivative.

After the same fixed-horizon/Tonelli averaging and native exit passage,
the exact Brier upper comparison is

    dB_(alpha,L)
       <=[H_new(alpha,L,tau)+C_(h_0) B_(alpha,L)]dtau
                                               +dR_(alpha,L),
    int_L R_(alpha,L)([tau_min,L])dL
                         <=C sqrt(D_alpha).               (AFT13)

This holds for small D_alpha, since
D_alpha Phi_sigma(D_alpha)=o(sqrt(D_alpha)).
Every tail and true exiting receiver remains included.

The whole new filtered sender in AFT11 is UNPAID. AFT13 is a reduction
of live-field and source terms, not a bound for that sender.

## 6. The fine integral remembers the original exponent alpha

Assume the same normalized spatial modulus for theta_alpha,

    |theta_alpha(t,x)-theta_alpha(t,y)|
         <=exp(C alpha)|x-y|^(alpha/(1+sigma)),

in the prescribed fixed-alpha native limit. Changing the law or
adding tolerance does not replace alpha in this modulus by D_alpha.

The fixed-h_0 family, its moments, and AFT10 allow LFB's actual
classifier/layer-cake proof on the new law. It gives

    int_(z_0)^(c_*/alpha) bar B_alpha(exp(-z))dz
                  <=C[1+D_alpha/alpha].                   (AFT14)

The spatial deficit contributes D_alpha/alpha. The live-field
replacement contributes D_alpha times the z-range length, also
D_alpha/alpha. The correlated displacement tail contributes a
structural constant. The prior is fixed while z varies.

At tau=L the physical age is zero and the shot weight is one.
The initial product birth after the fixed g_R tilt still gives a
uniformly positive coarse face, with its original O(alpha) initial
field error. None of the additional finite reset activity has occurred
at that face.

## 7. Exact generalized-amplification tradeoff

Let Gamma, G, H and mathcal G be as in GAC v2. In particular G>=1,
G is fixed, continuous and nondecreasing, and

    H(Z)=int_(z_0)^Z dz/G(z) tends to infinity.

Suppose the COMPLETE new residual H_new in AFT11, on this very family,
obeys the still-unproved bound

    H_new dtau <=[A_(alpha,L)+Gamma] B_(alpha,L)dtau
                                             +de_(alpha,L),
                                                               (AFT15)

with A>=0 of bounded or uniformly tight total horizon clock, and with
the exact extra error int_L int mathcal G de tending to zero.
This is a DIFFERENT current premise from the original unmodified law.

The same deterministic-floor averaging as GAC now yields

    coarse <= C [1+D_alpha/alpha]/H(Z_alpha)
                +C G(Z_alpha)sqrt(D_alpha)
                +C int_L int mathcal G de,                 (AFT16)

or the corresponding fixed-K tight-clock version. No factor
D_alpha/alpha is omitted.

For epsilon_alpha=alpha L_alpha and fixed T, sufficient requirements
are

    (1+L_alpha)/H(Z_alpha) ->0,
    G(Z_alpha)sqrt(alpha L_alpha) ->0.                     (AFT17)

They can always be met by SOME slowly increasing L_alpha for any
fixed GAC-admissible G. Use GAC's deterministic floor choice

    Z_cap=alpha^(-1/2),
    Z_cross=first z with G(z)=alpha^(-1/4), or infinity,
    Z_alpha=min(Z_cap,Z_cross),

and choose, for sufficiently small alpha,

    L_alpha=min{sqrt[H(Z_alpha)],
                  log log(exp(exp(1))/alpha)}.             (AFT18)

Both entries tend to infinity. Since H(Z_alpha)<=Z_alpha<=alpha^(-1/2),

    L_alpha/H(Z_alpha)<=1/sqrt[H(Z_alpha)] ->0,
    G(Z_alpha)sqrt(alpha L_alpha)
                          <=alpha^(1/8) ->0.              (AFT19)

Also D_alpha tends to zero. The floor, tolerance, finite M(alpha),
fixed h_0 and all other parameters are fixed before the classical
and true-exit passage at each alpha.

For the coefficient-one first-log clock, the simpler sufficient
choice is L_alpha=o(log(1/alpha)) with a power floor
Z_alpha=alpha^(-r), r<1/2. For the next critical iterated log,
L_alpha=o(log log(1/alpha)) works with the corresponding logarithmic
factors in the amplified native error. These are examples of the
same exact tradeoff, not new current estimates.

## 8. What has and has not improved

The extra tolerance buys a concrete amplitude/rate threshold:
for the alpha^2 cosine calibration, rates below L_alpha/alpha no
longer force the accepted velocity interval to collapse.
The exact source cap improves where A_W/epsilon_alpha is small.

It does not yield that small ratio on most actual senders, remove
the branch or receiver-boundary conditions, prove a common product
minorization, or prevent collapse at larger rates. The conditional
closing allowance in AFT17 pays controlled native error, but it
does not pay the added filtered homogeneous sender.

The next use must prove AFT15 on this same enlarged family or obtain
a separate actual communication estimate. No such statement is
established here.

## Exact evidence

- CAV v2, curvature_adapted_safe_resets_and_accepted_velocity_volume.md,
  6afb434009ce944069301ece1ae8c2814f8b583d; audit
  2c674764eddf509df6aa80abc248d6e363274304.
- NPC, normalized_proposal_count_and_adaptive_reset_mixture_work.md,
  6f887c1742cb9e966841b643d2a6ce4421b01519; audit
  a5f0d3eb59d4ee9ec4388e8aa4ef32710279e503.
- FCG v2, flat_core_ground_state_for_adaptive_filtered_resets.md,
  c2c49d6b02fec27d1d2b795482503c77d2a5cb29; audit
  42bcd3b7c8ab5cf6088a62086e8a65aa8861a358.
- NPE, normalized_count_entropy_on_adaptive_reset_law.md,
  abd44ddffd12953e2994b79df4f5e38fb96f9e83. Its independent audit is separate.
- LFB v2, integrated_logarithmic_fine_budget_and_critical_clock.md,
  c70dd6a3dca90da8b3718f11048982872a779bbe; audit
  b069a51a5a4a321e86142537291e45ab49590912.
- GAC v2, integrated_fine_budget_and_general_amplification_criterion.md,
  369338011ea2f0a62edd4920776cbb9245f73264; audit
  96f095b93b0a178781a83c3fa06d95107c335547.
- PFA v2, pointwise_filtered_reset_acceleration_and_receiver_collapse.md,
  36da1038718b26d65ff5dad1977973196bf6fbf5.

Written and preserved through the functioning GitHub connector during
the executor outage. No local numerical execution is claimed.
