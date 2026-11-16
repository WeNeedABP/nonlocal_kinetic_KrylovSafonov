# Independent audit of the finite-feedback conditional moment bound

Date: 2026-11-16 UTC. Auditor: `/root/native_information`.
Frozen candidate: FAM26 v1,
`notes/challenge_finite_feedback_activity_actual_conditional_moment_bound.md`,
Git blob `91081589bc39ed754e8308ef7312c6d90eb25d1a`.

**Verdict: NO_GAP_FOUND in FAM1--13 and the stated finite-envelope scope.**
The actual spatial upper density, compact phase lower component and
unblurred conditional Gaussian moment lower bound all follow with the
displayed constants. This is a proper-class result. The audit does not
extend it to arbitrary infinite microscopic feedback, a killed law, or
the unrestricted target.

## Material independently read

I read the complete frozen FAM v1 and reconstructed its arguments below.
For its driver extension I also read the complete AIC source,
`research/2026-11-04-window/regularization_additive_inner_phase_compactness.md`,
blob `2d72acc538d218f142cfab5edcd422703982bc2b`, in particular AIC1--4.
The materialized file's Git hash was checked against the fetched source.
The full-row maximal estimate used below is independently reconstructed
by the large-mark split and compensated small-mark second moment; it
does not require a velocity first moment.

The separate external CAO theorem is not independently re-audited here.
FAM13 itself is the exact actual conditional matrix inequality required
at the stated interface. Direct two-color overlap follows already from
FAM12 and therefore does not depend on that external application.

## 1. The deterministic-driver extension is legitimate

The hypothesis is the strong finite envelope

    q_t(w)=lambda+b_t(w),   0<=b_t(w)<=B(w),
    B even,                K=int B(w)nu(dw)<infinity.

Thin actual marks, with independent auxiliary uniforms, at conditional
probability lambda/q_t(w). The retained base has deterministic
compensator lambda nu(dw)dt in the enlarged retained filtration. The
actual residual has compensator b_t(w)nu(dw)dt. Complete it with an
auxiliary marked Poisson construction of compensator
(B-b_t)(w)nu(dw)dt. The potential residual has deterministic compensator
B(w)nu(dw)dt and contains the actual residual pathwise.

The joint labeled point measure has deterministic compensator on the
disjoint union of the two mark spaces and no simultaneous points.
Its restriction to every finite mark region is a Poisson random
measure relative to the retained filtration. Exhaustion gives the
same statement for the stable base. Thus the base and potential
residual are independent drivers, independent of the genuine birth
sigma field; this includes the fresh receiver and immutable birth tag.
The assertion concerns these completed DRIVERS. It does not concern
independence of the accepted residual from the base or receiver.

Evenness makes the finite residual's compensated small-mark drift zero.
Its small first absolute moment is finite because its total activity is
finite. Large marks form a finite sum and require no integrable first
moment. Therefore FAM3 is the exact path identity in all 0<sigma<2.

This is the same legitimate extension used in AIC2. No actual future
increment path is frozen in place of the independent base driver.

## 2. The denominator bound counts actual possibilities without reweighting

Condition on the initial position, the complete base path and all
potential proposal times/marks. Their joint data remain independent
of the genuine receiver, whose conditional density is exactly r.
The accepted word may depend arbitrarily on that receiver and all
retained feedback, but it is one of the 2^N binary words.

For each fixed word, the spatial endpoint is T V_* plus a now fixed
translation. Its preimage of a Borel set E has receiver probability
at most T^(-d)||r||_infinity |E|. The pathwise union bound therefore
gives FAM4, and then

    P(X_T in E)<=T^(-d)||r||_infinity E[2^N]|E|
               =e^(KT)T^(-d)||r||_infinity |E|.

No alternative word's acceptance probability is asserted. In
particular state feedback does not invalidate this finite cover.
The conclusion is an ACTUAL spatial density upper bound, not an
upper bound on a separately chosen reference density. This distinction
is needed before division in FAM13.

## 3. The lower component belongs to the same population

The event of no potential residual proposal has probability e^(-KT)
and is independent of the birth variables and base driver. On that
event the actual continuation equals the base continuation. Hence
FAM6 is a measure inequality for the unchanged actual law.

To verify the base phase lower bound, remove the finite deterministic
channel j0 1_(B_Rm)(w)dw on H=[a/4,a/2]. The rest W is independent,
additive and even and is bounded above by the original stable row.
For any large R, splitting its marks at R/2 gives

    P(sup_(t<=b)|W_t|>R)<=C_(d,sigma,lambda,b) R^(-sigma).

Indeed the large-mark count has expectation O(b R^(-sigma)),
while the compensated small-mark second moment is O(b R^(2-sigma));
Doob's inequality supplies the same power after division by R^2.
The estimate is uniform in the subtracted channel. Thus R_L can be
chosen before R_m so that FAM8 has probability at least 1/2.

Conditional on one selected channel mark at tau and on the entire
rest path, the affine map from (v_*,w) to endpoint phase has block
matrix

    [ T I   (T-tau)I ]
    [  I        I    ]

and absolute determinant tau^d. Solving it gives exactly FAM10.
All inverse receiver and mark values lie in fixed compact sets for
|x|<=R_y, |v|<=1, |X_*|<=R_x, T in [a,b] and the retained event.
One may therefore choose R_m and R_v once, independently of K and
the feedback. The density j0=lambda R_m^(-d-sigma)/2 lies below
lambda|w|^(-d-sigma) throughout B_Rm, as required.

The exactly-one-point joint law on H is

    exp(-ell0|H|) j0 d tau dw,   ell0=j0|B_Rm|.

The receiver density on the inverse set is at least r_*(R_v).
The inverse Jacobian is tau^(-d)>=(a/2)^(-d). Retaining the rest
event of probability at least 1/2 and integrating tau and the
actual spatial birth measure proves the displayed c0 in FAM11.
Every tail of the actual base remains; the proof retains one
positive event of that law and does not truncate the law itself.
Multiplication by e^(-KT) then proves FAM12.

## 4. The actual matrix ratio and age mixtures

On the target spatial compact, FAM12 gives for every vector z in
R^(d+1) the matrix-density lower bound

    z^T M_T(x)z >= c0 e^(-KT)
       int_(|v|<=1) e^(-|v|^2)|z dot (1,v)|^2dv
                >=c0 gamma_d e^(-KT)|z|^2.

The actual denominator from FAM5 is at most
e^(KT)T^(-d)||r||_infinity. Since T>=a and T<=b,

    A_T(x)>= [c0 gamma_d a^d/||r||_infinity]e^(-2Kb) I,

for p_T-almost every target x. This is FAM13, with no inferred
pointwise spatial density lower/upper substitution. The numerator
and denominator refer to the same population.

A finite mixture of genuine birth times preserves both bounds at
the measure level before their division, provided all observed ages
are in [a,b] and the same receiver and compact-source constants apply.
For a finite nonnormalized population the common mass factor cancels.
Conditioning on either immutable color and normalizing its positive
birth mass gives the same calculation, since the driver independence
was relative to the full genuine birth past.

For a positive bounded endpoint ground g, the numerator lower bound
is multiplied by inf_(|v|<=1)g(v), and the denominator upper bound by
||g||_infinity. Thus the claimed grounded conditional matrix follows.
This is endpoint weighting of the declared law, not an unexamined
change of its physical dynamics.

## 5. Failure-mode tests and exact limit of the conclusion

- An atomic spatial birth causes no difficulty: the independent
  fresh receiver supplies the first affine coordinate and one actual
  base mark supplies the second.
- Arbitrary spatial/velocity/history feedback may make the actual
  acceptance word discontinuous in the receiver. The finite union
  argument needs no regularity of that word.
- A completed driver is not replaced by the whole actual future
  increment path; the latter can reveal the receiver and would
  destroy the conditional-density argument.
- The finite envelope is essential in this proof. For a cutoff rho,
  K_rho may grow as rho^(-sigma). Both the branch count and the
  no-proposal event then yield the stated exponential deterioration.
  Finite quadratic activity alone does not bound that deterioration.
- A later survival condition or an unverified extension outside the
  original validity region is not permitted. The theorem expressly
  assumes the existing conservative continuation on its full strip.

The mathematical assertions and the candidate's provenance claims
are consistent with these checks. FAM supplies a rigorously quantified
proper-class conditional-moment/overlap mechanism; it does not pay
the arbitrary-row native current or prove the target Holder theorem.
