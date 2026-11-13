# Independent audit of counted harmonic energy and polynomial source age

Date: 2026-11-13 UTC. Auditor: /root/current_bound.

Exact source audited:
notes/counted_harmonic_energy_and_polynomial_source_age_floor.md,
HPA v1, Git blob 51a5fcb9f517c62ea3155d1cd1c2315f6646427c,
under research/2026-11-13-continuation/.

Verdict: **NO_GAP_FOUND in the stated auxiliary and conditional scope.**
The count-linear full harmonic energy, the polynomial age/floor choice,
and the retained posterior-energy comparison are supported. No source
sign or target theorem follows from this review.

## 1. Harmonic square and the actual receiving count product

With F_t=U(t,Z_t)-I, the same-law conditional reward identity makes F a
bounded martingale before the reward. Its predictable jump bracket is
the FULL natural Gamma_Q U, including every large receiving mark.
Consequently E int k=E F_A^2-E F_0^2, and conditional Jensen gives
E F_A^2<=E|Y-I|. This proves HPA2.

At a selected genuine reset, the jump of N F^2 is
N_- Delta(F^2)+F_receiving^2. Therefore the correct compensator is

  E[N_A F_A^2]
  =E int N_- Gamma_Q U dt
     +E int a int eta(dy)|U(t,X_t,y)-I|^2 dt.

The source is its actual receiving value, not the incoming square.
Both terms on the right are nonnegative. The fact that the bracket
already includes reset jumps does not double-count: N_- times their
increment and the extra unit of count are the two distinct terms of
the exact product rule.

The stated localization is legitimate. At a stopped time rho<=A,
F_rho^2<=E[|Y-I||F_rho] conditionally, so
E[N_rho F_rho^2]<=E[N_A|Y-I|]. Fatou bounds the compensators. Bounded F,
integrable N_A and finite unweighted harmonic energy then remove the
localization and identify the terminal product. HPA4 follows with its
stated dependence on the fixed rate a.

For HPA5, N_H is not inserted as a predictable integrand. Instead
Tonelli is followed by E[N_H|F_t]=N_t+a(H-t). This is justified by the
deterministic actual reset compensator; independence from the phase or
tag is unnecessary. It yields the final-count energy bound directly.
The actual source-future sum is bounded pathwise by N_A K, proving HPA6.

## 2. Recent instantaneous work and literal field errors

The seeded weight satisfies
L_h(t)<=1+N_A/(a h) on [0,A]. Multiplication by the nonnegative
instantaneous density k and HPA2/HPA5 give CD/h. This is precisely the
claimed bound; integrating the age kernel cannot remove h when applied
to an unrestricted instantaneous density.

The two HPA8 calibrations are also valid under HPA1. For the recent
population, adapted conditioning gives

  E int L_h |U-I|
    =E[|Y-I| int L_h]
    <=E[(1+N_H/a)|Y-I|].

For the literal product source, optional conditioning at each actual
reset receiver followed by Campbell gives its time-integrated error
as a^{-1}E[N_A|Y-I|]. No posterior under a different source density
is substituted. These are field-label errors only.

## 3. All exponents in the new deterministic choice

Let Z_alpha and h_alpha be exactly HPA9. A finite value of G on each
finite z interval implies both candidate cutoff scales tend to infinity.
Continuity of nondecreasing G makes the crossing cap legal and gives
G(Z_alpha)<=alpha^{-1/8}. The logarithmic cap gives
tau_min>=alpha^{1/8}; hence h_alpha=alpha^{1/2}<=tau_min.

The resulting powers are:

- product/recent fine excess: h/tau_min<=alpha^{3/8};
- fully amplified physical refit: G h/tau_min<=alpha^{1/4};
- harmonic label replacement:
  alpha Z G<=C alpha^{7/8} log(1/alpha);
- fully amplified recent instantaneous bracket and literal field-source
  label errors: G alpha/h<=alpha^{3/8}.

Each tends to zero. The physical-time/horizon double integral in HPA13
is bounded by the same nonnegative common-strip energy after Tonelli,
with only fixed horizon factors. No pointwise-in-time field or bracket
estimate is assumed.

RPI's estimates need only h<=tau_min; its earlier much smaller age was
an example, not an extra hypothesis. Thus the new constant age is
compatible with its exact current and fine-face proofs. There is no
h' term. The parameters are fixed before removal of the original
classical and true-exit errors, so an unremoved inverse-h error is not
silently assigned a vanishing size.

The GAC reciprocal integral still diverges along ANY Z_alpha tending
to infinity. Its argument does not require a power-size logarithmic
interval. A single good horizon set for tight A clocks still applies
above the common floor. Thus the slower cutoff does not compromise
the stated conditional comparison principle.

## 4. Retaining posterior energy with a paid field error

For vectors a,b and 0<epsilon<1,

  |a-b|^2 >= (1-epsilon)|b|^2
             -(epsilon^{-1}-1)|a|^2.

Apply this at each actual physical mark with a=Delta U, b=Delta u
and integrate the COMPLETE nonnegative natural row. The field term
is exactly Gamma_Q U and is paid by HPA13. This verifies HPA14--15.
The posterior u is unchanged throughout; no product-source predictor
is inserted into this square.

This comparison leaves the source minus a fixed fraction of the
actual posterior energy. It gives no estimate of that signed expression.
The source's ordinary-parent spatial marginal, its full birth/death
normalization, and the transport/reset commutator all remain.

## 5. Exact dependencies and limits of review

I read HPA in full and inspected HVR
39f5d7e13dbbb32466bbae912a7c1c5a05834c14 at the harmonic calibration,
variance identity, refit errors and source commutator. The RPI source
c97e547dc218923932421673fae4909986dfd7c8 and GAC
369338011ea2f0a62edd4920776cbb9245f73264 had already been read and were
used at their exact stated scopes.

The harmonic-adjoint existence and native counted input are separate
NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9 premises. This audit
does not independently enlarge NLA or HVR beyond those displayed uses.
The PRS work-potential/instantaneous-density distinction is consistent
with the separately audited corrected PRS v2
f120a649cca1330799b33b2e262f122b671f4a2d; its earlier optimized-count
domain issue has no role in HPA.

This is a scoped written mathematical audit, not machine-checked
formal verification. The exact remaining action is a same-law signed
estimate of HPA15's source minus posterior jump energy, or HVR26's
source minus its full physical square.
