# Audit of the weighted intrinsic PMG bridge potential

Date: 20 November 2026. Reviewer: `/root/native_challenge`.
Candidate: `notes/mollification_weighted_intrinsic_bridge_potential.md`,
exact **762507c03b4ff3628613fb9b3a39697ed9130a1c** (WIP34), read in full.
Result: **NO_GAP_FOUND for the stated bounded mark-interior potential,
actual weighted source action, and bounded-multiplicity added debit.**
The signed matrix remainder and critical base term remain unabsorbed.

## 1. Intrinsic Ito identity

I reconstructed the displayed identity from db=H dW and
d log h(B)=|b|^2 ds/2+b.dW. Specifically,

    d[(1-s)|b|^2]
      =[-|b|^2+(1-s)||H||_F^2]ds
                                  +2(1-s)(Hb).dW.

Adding four times d log h gives drift
|b|^2+||J-I||^2/(1-s) and noise (2J+2I)b. Thus P1--2 have
the claimed constants and signs. Bounded positive tilt, heat score
bounds and the PMG Jacobian bound imply bounded Z and
|xi|^2<=4(1+M/m)^2 K. Evenness gives b_0=0, so Z_0=0.

The cut weight omega=q/(q+c0) has derivative
-Q c0/(q+c0)^2. Its product with bounded Z vanishes at the endpoint,
while Z_0=0 gives the incoming face. No terminal Hessian trace is
required. Physical trace/age faces are therefore unchanged; the
modified feature is only used inside a filled zero-physical-duration
mark.

## 2. Actual height source and current completion

For dU=zeta.dW, the logarithm of U^(-p) contributes martingale
-p(zeta/U).dW and drift p|zeta/U|^2/2. Adding epsilon omega Z and
then exponentiating gives P7 exactly, including the full cross
quadratic variation inside |m|^2/2.

Weighted Cauchy--Schwarz yields

    |-p a+epsilon omega xi|^2
       <=(2p+epsilon omega Cxi)
                    [(p/2)|a|^2+epsilon omega K],

which implies P8 because 0<=omega<=1. If k=2p+epsilon Cxi,
the defined chi obeys 1/(2chi)=1/2+(1-delta)/k.
Therefore |m|^2/2+L is at least |m|^2/(2chi)+delta L.
The original curvature B_i=p(p+1)g_i|a_i|^2/2 converts the first
part of delta L to exactly delta exp(epsilon omega Z)B_i/(p+1).
The last adverse term has the correct absolute-value sign. This
proves P9 on the actual bridge, without multiplying a previously
unweighted coefficient estimate by an arbitrary posterior.

The observation current is the conditional expectation of
gtilde sigma m. Its Hellinger pairing is bounded by
sqrt(chi S_m I_A/2), where S_m is the observed first source in P9.
Minimizing S_m-sqrt(chi S_m I_A/2) subtracts chi I_A/8. The
diffusion contributes I_A/8 plus the explicitly retained R_A;
mirror covariance differentiation contributes -bQ I/4.
This verifies every coefficient in P11. The stated b restriction
leaves (1-chi)lambda_* QI/16.

The exp(plus/minus 2epsilon K0) comparison for tested original
source correctly combines one feature multiplier and one first-
variation ratio. The intrinsic reserve remains on the same latent
history/output source carrier. P12 is an exact identity for its
square discrepancy and does not control the frozen scalar theta/Q.

## 3. Added debit and rate conversion

RGT34, exact **5ef555784a4c9e931ff6b33cbfbfe58f4a7588c7**, was
independently reviewed in my audit
**864a25ad460c84e720e6ce50721444fcc237cba9**. Its reference variance
rescaling m(s) is bounded above/below and uses the same physical
pre-parent/base observer. Multiplying by P6 therefore proves P14.

Under Q'=m(s)Q, the new scalar weight becomes exactly

    m(s)^(a+1) Q' c0/[Q'(1-s)+m(s)c0]^2.

Replacing the denominator by its m_min version and integrating s
gives an upper bound m_max^(a+1)/m_min. Thus this NEW weight has
bounded multiplicity, unlike the old logarithmic RGT weight. Also

    int nu_a(dQ) Q/(Q+c0)
        =[c_a pi/sin(pi a)] c0^(-a),

which verifies P16. The physical Gaussian action coefficient c is
retained, so sufficiently small epsilon pays only a declared small
fraction of that action. The separate critical base term
epsilon c0^(-a)E_base is not removed by this argument.

The candidate correctly retains the exact signed R_A, rather than
claiming that a square coefficient reserve automatically absorbs
its linear singular term. The proposed later derivative-energy
extension is not part of these exact bytes and is not covered by
this audit.
