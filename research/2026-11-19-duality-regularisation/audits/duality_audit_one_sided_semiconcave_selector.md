# Independent audit of the one-sided semiconcave selector

Date: 2026-11-19. Auditor: `/root/adjoint_duality`.

Candidate: `notes/root_one_sided_semiconcave_selector.md`, exact blob
`dc05113153b9880f6b186273d927c896046d660e` (OS).

Verdict: **NO_GAP_FOUND in U1--U20 with the stated fixed-stage source
premise and the source-passage interface now supplied below.** The
retention/common-mass parameter comparison remains unresolved. This
audit does not promote that comparison to a theorem.

I read the complete candidate and reconstructed its scalar bounds,
radial integrations, finite thinning construction, likelihood,
common-component propagation, and conditional logarithmic estimate.
The full native source inputs were read in
`mollification_global_height_guard_and_conditional_action.md`
(`8640beed086a04e7a13c4191372426f749e8aa2b`) and
`mollification_remaining_time_stable_smoothing.md`
(`c4d19502b439f8e5c936203ae15d5316093458c6`), together with their
matching independent audits. The constant-row reference overlap input
was reconstructed in my earlier audit
`duality_audit_relative_sign_path_equivalence.md`
(`d662cc0fd125bcf101d499e26033a43c634b999b`). The historical FEC
description in OS is treated as provenance, not as an unread premise
of any calculation below.

## 1. One-sided sign and the full mark integrals

For D<=0 the Pucci-minimizing row is the upper endpoint u, and OS's
q equals u exactly. For D>0 the minimizing row is ell, while

    q-ell=(u-ell)(1-D/sqrt(D^2+e^2 F^2)).

Multiplication by D and the half-centered generator normalization
give U3 with the stated sign and factor. For x,a>=0,

    0<=x(1-x/sqrt(x^2+a^2))<=min(x,a).

Using D_+<=2 K_F |w|^2 therefore gives

    integral min(2 K_F r^2,eF) r^(-1-sigma)dr
       = C_sigma K_F^(sigma/2)(eF)^(1-sigma/2).

Both integrals are over the complete half-line: the small part is
finite because sigma<2, and the large part because sigma>0. The
same split for min(1,2 K_F r^2/(eF)) proves the L1 variation U6.
The squared variation follows either by its own radial split or
boundedness of u-q times that L1 bound. Large negative curvature is
never bounded by a positive semiconcavity constant or discarded.

The deterministic envelope rho in U7 lies between 0 and u-ell and
dominates the actual deficit u-q at every source. This pointwise
deterministic envelope is what licenses the finite proposal process;
an expected action estimate alone would not license that process.

## 2. Focusing powers

For F=min((U+Sc)^beta,M^beta), the cap is concave and nondecreasing,
so it preserves upper semiconcavity with the displayed factor
beta(Sc)^(beta-1). Dividing by the positive floor (Sc)^beta gives
exactly beta K(c)/(Sc), with no extra power of beta or S.

Substituting K(c)<=C Q0 c^(-2/sigma) log(eT/c)^p and
e=e0(c/T)^k into the source error yields

    C e0^(1-sigma/2) (beta Q0/S)^(sigma/2)
       T^(-k(1-sigma/2))
       c^(-1-sigma/2+k(1-sigma/2)) log(eT/c)^(p sigma/2).

After c=Ts, the total prefactor is
`(beta Q0/(ST))^(sigma/2) e0^(1-sigma/2)`. The integral at zero is
finite precisely under the sufficient strict condition
k(1-sigma/2)>sigma/2 used in U12. On the fixed preterminal fraction
c in [T/2,T], the same calculation with the L1 deficit gives
`C (beta Q0/(ST))^(sigma/2) e0^(-sigma/2)` for U14.

Thus the source and proposal costs still have opposite e0 powers.
The candidate explicitly retains that tradeoff and does not infer
parameter closure merely from absence of an extra observation width.

## 3. The actual law, upper density, and a literal common component

The deterministic baseline k_*=u-rho lies in [ell,u]. Independent
additive k_* noise plus a finite Poisson proposal stream of intensity
rho nu dt, accepted at rate (q-k_*)/rho, has exactly generator L_q.
The acceptance rate is in [0,1]; the value on rho=0 does not matter.
Chronological interlacing constructs a unique transition family on
every preterminal interval. This uses the actual source row and
does not impose source-receiver symmetry.

The likelihood with respect to the upper-u additive law is U15.
Since q/u remains in a compact subset of (0,1],
`|log(q/u)|<=C(u-q)`. The log-jump sum has finite expected absolute
variation under the reference; the compensator is deterministically
bounded. The exponential is a true likelihood by finite-rate
approximation or direct identification with the interlaced law,
and it is bounded above by exp(A_prop). Consequently U16 gives
absolute continuity at every strictly positive preterminal age,
including from a point entrance. No corresponding assertion is made
for arbitrary rough admissible rows.

On the event of no proposal, the actual path is exactly its additive
k_* path. This event is independent of the entire baseline path and
has probability exp(-A_prop). Hence U17 is a genuine measure
minorization. Decomposing k_* into ell plus the same nonnegative
deterministic remainder for the two entrances preserves a reference
common submeasure under convolution. The factor in U18 is therefore
exp(-A_prop) beta0, with one beta0, not beta0 squared. Subsequent
propagation must, as OS states, use the SAME q-transition family.

Bounded even stable characteristics supply the cadlag extension at
the deterministic focus and stochastic continuity there. The
propagated terminal common submeasure need not have a density.
This conclusion does not interchange a preterminal density estimate
with an unproved terminal density statement.

## 4. Source passage and conditional action

OS Section 7 originally marks an explicit interface as pending.
It is supplied by
`notes/duality_same_row_semiconcave_source_passage.md`, blob
`1a8d2f565af07108adc231acdea6e15f523a0f61`, independently audited
at `audits/challenge_audit_same_row_semiconcave_source.md`, blob
`e7e33c614041335970267ab7a6c159581aebb565`.

That companion fixes the unsmoothed q-law before regularization.
In forecast coordinates the constant upper operator commutes with
fixed phase convolution. The sole commutator is

    P_delta[(L_u-L_q)F]-(L_u-L_q)[P_delta F],

which tends uniformly to zero on each fixed-stage preterminal
interval because the finite perturbation has the common integrable
envelope rho and is uniformly continuous. A time-only exceptional
set, time-AC Dynkin, actual occupation absolute continuity, and
nonnegative Fatou justify the complete source inequality from the
original entrance. No row is selected from the mollified profiles.

For the action, with x=D_+/(eF),
`x^2/(1+x^2)<=x`. Together with the retained source reserve
R>=c_R integral |D| nu, this gives U19 directly. Applying the smooth
logarithmic chain rule before removing the auxiliary convolution,
and then conditional Fatou, proves at every bounded stopping restart

    E_tau integral_tau^t0 R/F
       <=log F(tau,Z_tau)-E_tau log F(t0,Z_t0)
                                      +integral_tau^t0(a0+ae).

The ceiling M^beta and floor (S(T-t0))^beta yield U20 exactly.
This proof does not assume a generalized Ito formula for the
unsmoothed semiconcave field. The discarded logarithmic jump
dissipation is nonnegative and can alternatively be retained.

## 5. Scope and remaining issue

The audit accepts the declared global guarded original-contact
source U10 and its fixed-stage limiting order. It does not assert
that an arbitrary positive semiconcave field has that source.
Original receiving tails, contact reserves, and finite native
residuals remain part of the source premise and its prescribed
limits. The theorem is proved in the candidate's stated beta range;
enlarging that range is a separate, plausible refinement and is
not needed for this verdict.

The actual common mass, actual retained curvature, and source
inequality are now compatible with one and the same preterminal
and terminal law. A strict quantitative comparison of colour
retention against that common mass has not been established.
Neither this audit nor the companion source passage proves the
original unrestricted Holder theorem.
