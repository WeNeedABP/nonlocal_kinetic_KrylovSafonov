# Independent audit of randomized stops and both actual-current transfers

Date: 3 November 2026. Auditor: /root.
Verdict: NO_GAP_FOUND for the exact auxiliary scopes below.
This is not a resolution of the unrestricted target.

## Frozen versions read completely

- ICC, `pairing_immutable_color_common_chart_criterion.md`,
  8cd844bd971787d86a170347d1244c75a13bbc07, together with its REQUIRED
  source correction ICS, `pairing_colored_cdf_source_correction.md`,
  65a7d6c6c7b855b2c8a279df0c1420dfe7450148.
- RFC, `pairing_randomized_fidelity_continuous_clock_transfer.md`,
  5f5d0ffd7dba356623fee72f2c4e773e7ca0dc2d.
- RVC, `pairing_randomized_fixed_velocity_binary_work.md`,
  0bdf8fe8a4b11ce565e1f8fc5d3025048f9b0b64.
- KCT, `alternative_stopped_broad_mixture_copy_current_transfer.md`,
  e2deac5b94b709d4e98cdf6826e0b44f1d364d1e.

The inherited MC/MCT, BCM, FSG/UCR, KRC and EWR/CST ingredients
retain the precise versions and hypotheses recorded in these notes.
I reconstructed the new arguments as follows.

## 1. Continuous random thresholds remove fixed-time death atoms

Condition on the entire unchanged original path. At a fixed positive
time t the running fidelity maximum is almost surely continuous:
the original jump compensator has a time density, position is
continuous, and the original profile is continuous. A threshold whose
first strict crossing is t lies in the interval between that maximum's
left and right values. That interval has zero length at this t. The
independent initial continuous threshold therefore gives P(tau=t)=0.
Any integrable path/threshold-dependent weight also assigns zero
expected mass to this event. Absolute continuity in time is neither
needed nor proved.

The same reasoning applies to the running velocity maximum and an
independent velocity threshold. Their minimum retains atomless
positive-time deaths. Possible immediate death stays at the initial
face, and no artificial kill at the terminal horizon is introduced.
The original martingale/row law is unchanged by the independent
initial enlargement. Doob and the original velocity maximal estimate
give the stated O(1/K)+O(R^(-sigma)) ordinary loss.

## 2. The death WEIGHT and death PHASE have different chronology

At a source-caused death, the product rule initially includes both
the newborn source and the negative POSTweighted killing term. Those
newborn contributions cancel. What remains is a source sum over
strictly surviving events s<tau and a negative face with

                    W_eta(tau-) at phase Z_tau.

The PREweight excludes the simultaneous newborn; the phase is the
true overshooting POSTphase. This is exactly RFC9--10, without
putting a future survival flag into a predictable compensator.

For the recent-age contribution, eta Z_eta(tau-) is a finite sum
over strictly positive lags and tends to zero pathwise, dominated
by eta+N_T/nu. This proves total-variation convergence of the true
weighted deaths. The alive age occupation, tested on continuous
phase functions, converges to the surviving POSTarrival by right
continuity and dominated convergence. Both signs remain present.

## 3. The continuous common chart and colored transfer are legitimate

The same finite measure C dt+E[(1+N_T/nu)delta_tau] dominates all
actual sources and is atomless on the retained positive-time buffer.
Its cumulative clock is continuous and strictly increasing. Weighted
CDF continuity follows from no fixed-time death/source/velocity jump,
the original atomless X_t marginal, and an integrable weight supremum.
MCT's forward-map and injective inverse argument therefore applies
at each fixed profile; it requires no time density for the clock.

The colored lift has an extra opposite-color linear pair term. ICC
correctly isolates it. For RFC's genuinely alive populations the
original fidelity clearance pays its exponential crossing clock.
Multiplication by the actual two cohort weights is paid by
Cauchy--Schwarz and the finite source-count moments. No independence
between a count and a future crossing clock is used. The common
measure clock is handled by determinant ratios at common observation,
not by calling a singular time-source density bounded.

This gives normality of both linear colored lifts. Physical current
convergence, uniform chart/inverse convergence and injective pushback
give their canonical own-chart limits. The original-U product limit
is distributional: continuity of U does not turn it into a uniform
total-variation estimate for its work.

For RVC the alive velocity bound and fidelity clearance additionally
give |I-I'|<=C_(K,R)|arctan(v)-arctan(v')| in the same observation.
The KRC determinant calculation then pays the colored CDF gradients
and the colored lift's projected base variation. This proves the
complete mixed work transfer with its exact numerator

                  G_i rho_(j,<r)+rho_i j_(j,<r)-j_i rho_(j,<r).

ICS is required when interpreting a colored CDF derivative: its
actual cumulative source G_i remains in the derivative. Source
conservation cannot remove that term for a nonconservative cohort.

## 4. KCT's stopped spatial reaction has an essential missing-birth term

Since X and I do not jump at velocity source times, compensation
before the genuine stop gives the ordinary alive spatial birth
dt p. Subtract the possible source at the stopping time. Thus

    A_X^H=dt p-C_kill,
    C_kill=nu^(-1) law of a source-caused death in (t,X,I).

With m=(1-eta)p+eta q, the exact spatial sources become

    S_m=(p-m)/eta-B_eta-C_kill,   S_p=-B_0.

The conservative affine reaction alone would be incorrect here.
The note retains this correction, its total mass at most p_d/nu,
and both true weighted/unweighted death faces.

## 5. The time-integrated dead-age ledger removes the inverse-age loss

After the genuine death, the old seed and all earlier source births
contribute at most a_eta=E[eta Z_eta(tau-);tau<=T] to the time
integral. A birth at death contributes at most p_d/nu. Strictly later
births are paid by the predictable stopped-count identity, at most
T p_d. Therefore

    int mass(q_dead)dt <= a_eta+(T+1/nu)p_d,
    int mass(p_dead)dt <= T p_d.

This uses the unchanged original future only for comparison. It does
not treat that future or its source count as independent of the stop.
The quantity a_eta tends to zero at fixed profile/stop; there is no
claimed uniform sharp-family rate.

## 6. The copied perspective identity retains all four faces

For E(v)=int v_1^2/(v_0+v_1), write b_v=v_1/(v_0+v_1). Its exact
source functional is Phi_b(S)=int[2b S_1-b^2(S_0+S_1)]. The two color
coefficients have absolute value at most one. With
R=int p_total(b_m-b_p)^2, direct expansion gives

       Phi_(b_m)(p-m)=E(p)-E(m)-R.

This proves KCT13 with the correct sign. The common reflected
kinetic copy supplies its actual regression velocity, and the
transport derivative is D=partial_t-partial_z. Multiplication by
exp[-a(t+z)] gives no interior weight derivative. Integration yields
exactly the two physical-time and two copy-time faces in KCT15.

The perspective is one-Lipschitz in colored L1 and the old-density
refit gives |E(m)-E(p)|+R<=3||m-p||_1. Since m-p=eta(q-p), the
reaction's inverse eta cancels BEFORE estimation. Decompose q-p
into conservative age error plus the two dead populations. BCM's
all-copy comparison pays the former; the preceding integrated ledger
pays the latter. Finite source coefficients pay B_eta, B_0 and
C_kill. The remaining four-face difference is O(eta).

Thus KCT23 is a signed whole-current comparison, uniform over every
positive lower copy face, with error

              O(eta)+O(J_eta)+O(p_d+a_eta).

The ordinary killed-to-original comparison follows from the same
four-face identity and bounded death-source coefficient, with error
O(p_d). Its initial deletion face is included. All passages use the
inherited full-tail local flux estimates and continuous observed
time traces; no nonlinear refit across an omitted time atom occurs.

## 7. Exact unresolved interface

These proofs make the same genuinely stopped populations available
in both current constructions. They do not equate the constructions.
RVC controls whole linear colored-CDF work. KCT controls the full
copied posterior current, with its regression/copy-heat component.
Neither supplies a bound for the nonlinear posterior derivative
multiplier needed to convert the former to the latter. The positive
copy-heat term identified in LCA/BHR is retained.

The valid order fixes profile, K, R, broad source and copy amplitude,
then makes eta small, uniformly in a later lower-copy choice. There
is no uniform clock-continuity modulus in the sharp-profile limit,
and no favorable absolute sign has been proved for the copied work.
The unrestricted theorem and its exact quantifiers remain open.
