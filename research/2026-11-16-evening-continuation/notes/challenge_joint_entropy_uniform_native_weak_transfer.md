# Fixed smooth joint entropies: uniform transfer of the complete native current

Date: 16 November 2026. Author: `/root/challenge_geometry`.
Abbreviation: **JET**, version 1.
Status: proved extension of BWT; author checked; independent audit requested.

This note permits a specific class of posterior-dependent coefficients
by proving their complete chain-rule identity and estimating every term.
It does not multiply the BWT weak estimate by an uncontrolled posterior
function. The resulting transport expression still contains BOTH mixed
carrier terms. APC shows why scalar convexity does not delete one of them.

## JET1. Identical law and fixed entropy class

Keep exactly BWT1's original full-row one-dimensional law, endpoint
ground g(v)=c_g<v>^(-1-sigma), bounded beta(v)=arctan(v), immutable
binary I, and ONE native harmonic U in [0,1]. Work on the same bounded
prereward strip J AFTER the last external cohort birth. Set

    delta=integral_J E[g|U-I|]dt,
    W=integral_J E[g Gamma_g U]dt,
    a=sigma/(1+sigma).

The same native application has delta+W<=C d_j. All constants retain
the actual finite cohort mass and strip length as in BWT/BPA.

Let eta be a FIXED C^3 function on a neighborhood of the compact convex
rectangle

    K=[0,1] times [-pi/2,pi/2].

Use its C^3 norm on K and a fixed neighborhood in all constants. Convexity
is optional for the identity and estimate; if eta is convex, its Bregman
remainders are nonnegative. A sequence of entropies with diverging C^3
norm, including untruncated logarithmic endpoint singularities, is not
covered uniformly.

For A=U or A=I write Z_A=(A,beta). At any FIXED positive Gaussian
spatial observation scale epsilon, use the ONE weighted original
posterior from BWT. Let

    p=observed weighted mass,
    m_A=E_mu[Z_A|Y]=(u_A,b),
    j=p E_mu[V|Y],
    J_A=p E_mu[V(Z_A-m_A)|Y]=(J_A_scalar,J_beta).

Here J_A_scalar is BWT's J_U or J_I; the vector notation is confined
to this note. Define the entropy defect and centered flux

    D_A=p E_mu[eta(Z_A)-eta(m_A)|Y],
    F_A=p E_mu[V D_eta(Z_A|m_A)|Y],

    D_eta(z|m)=eta(z)-eta(m)-grad eta(m) dot (z-m).       (JET1)

Centering implies D_A=p E_mu[D_eta(Z_A|m_A)|Y]. All physical fluxes
are finite because eta and Z_A are bounded and |v|g(v) is bounded.

## JET2. Exact full-mark chain rule

For a physical jump define

    dZ_A=(A_post-A_pre, beta_post-beta_pre),

and the full jump Bregman source

    B_g eta(Z_A)
      =integral D_eta(Z_A+dZ_A|Z_A)
                   q(w)g(v+w)/g(v)|w|^(-1-sigma)dw.       (JET2)

The tag I never changes at a physical jump. The actual U satisfies
(partial_t+v partial_x+L^g)U=0, while beta has generator L^g beta.
The original weighted chain rule therefore gives the moment source

    E[k_epsilon g {eta_beta(Z_A)L^g beta
                         +B_g eta(Z_A)+V_g eta(Z_A)}].

The canonical natural drift is included in L^g; its ordinary chain rule
has already been used here. There is no omitted drift compensation.
Subtracting the perspective source of p eta(m_A) and the spatial flux
products gives the exact identity

    partial_t D_A+partial_y F_A+T_A=R_A,                 (JET3)

    T_A=J_A^T D^2 eta(m_A) partial_y m_A,               (JET4)

    R_A=E[k_epsilon g {
             [eta_beta(Z_A)-eta_beta(m_A)] L^g beta
             +B_g eta(Z_A)+V_g D_eta(Z_A|m_A)}].         (JET5)

The noise scale is fixed in physical time. Moving observation scales
would add their actual generator terms.

For clarity, JET4 is the COMPLETE expression

    eta_uu(m_A) J_A_scalar partial_y u_A
      +eta_ub(m_A)[J_A_scalar partial_y b
                              +J_beta partial_y u_A]
      +eta_bb(m_A) J_beta partial_y b.                   (JET6)

Every posterior-dependent coefficient in the theorem is included only
through this exact expression. No summand is estimated separately.

## JET3. Defect and physical-flux comparisons

Let Delta=U-I and d_epsilon=E[k_epsilon g|Delta|]. The two posterior
means obey |m_U-m_I|<=d_epsilon/p. The mean-value theorem on K gives

    |D_U-D_I|<=C_eta d_epsilon.                         (JET7)

The Bregman differences in the flux are bounded by
C_eta(|Delta|+E_mu[|Delta||Y]). Split the physical velocity factor at
R>=1. The bounded part integrates to at most C_eta R delta. For the
remaining tail, use boundedness of the Bregman factors and the ORIGINAL
unweighted cohort mass together with

    sup_(|v|>R)|v|g(v)<=C R^(-sigma).

Terms involving E_mu[|V||Y]E_mu[|Delta||Y] use the same conditional
velocity split, followed by output integration. No conditional
independence is invoked. Hence

    ||F_U-F_I||_L1(J times R)
          <=C_eta [R delta+R^(-sigma)]
          <=C_eta [delta^a+delta].                      (JET8)

The non-Bregman part of R_U-R_I is at most C_eta delta in L1 by
the uniform bounds |L^g beta|+|V_g|<=C from BPA.

## JET4. The full jump Bregman comparison

This is the additional estimate needed for legitimate joint posterior
coefficients. At the current point write

    z_0=(I,beta),        z=z_0+(Delta,0),
    d_0=(0,d_beta),      d=(d_U,d_beta).

The physical tag does not jump, so d_U=U_post-U_pre. The integral
Taylor formula is

    D_eta(z+d|z)
       =integral_0^1 (1-rho) d^T D^2 eta(z+rho d)d drho.

Subtract the same formula for (z_0,d_0). Terms involving a first
coordinate jump are bounded by C_eta[d_U^2+|d_U||d_beta|]. The remaining
beta-beta coefficient difference is bounded by

    C_eta (|Delta|+|d_U|)|d_beta|^2.

Since |d_beta|<=pi, absorb its |d_U| part into the mixed term. Thus

    |D_eta(z+d|z)-D_eta(z_0+d_0|z_0)|
       <=C_eta [d_U^2+|d_U||d_beta|+|Delta||d_beta|^2].   (JET9)

The bound is valid for every actual mark, including the entire receiving
tail. Integrating against the actual full row and original weight gives

    integral_J E[g |B_g eta(Z_U)-B_g eta(Z_I)|]dt
       <=C_eta [W+sqrt(W)+delta].                       (JET10)

Indeed, the first term is W. The second is paid by mark Cauchy--Schwarz
and the structural bound on integral_J E[g Gamma_g beta]dt. For the
third use Gamma_g beta<=C pointwise. This uses no source substitution,
no bound on derivatives of U, and no restriction to small marks.

## JET5. Uniform complete-current transfer

Use exactly BWT's negative norm, the supremum against psi in
C_c^1(J times R) satisfying

    ||psi||_infinity+||partial_t psi||_infinity
                         +||partial_y psi||_infinity<=1.

Subtract JET3 for U and I and apply JET7--10. This proves

    BOX:
    ||T_U^epsilon-T_I^epsilon||_(-1,1;J)
       <=C_eta [delta^a+delta+sqrt(W)+W].               (JET11)

The constant is independent of every epsilon>0. In particular the
actual native delta+W<=C d_j makes this difference tend to zero
uniformly in the positive observation scale.

For eta(u,b)=ub, JET11 recovers the BWT mixed-current transfer, up to
the inessential extra W term. For eta(u,b)=u^2 it recovers its binary
variance current. If eta depends on u alone, the mixed beta terms in
JET9 are absent, and the improved bound is

    ||T_U^epsilon-T_I^epsilon||_(-1,1;J)
                    <=C_eta [delta^a+delta+W].          (JET12)

More generally this improvement holds when eta has no mixed or variable
beta-beta Hessian contribution to JET9.

JET11 does not estimate J_beta partial_y u separately. Even for fixed
convex eta, JET6 always retains the companion mixed term and the diagonal
currents. APC realizes their transport sign obstruction under actual
full-row product-born dynamics.

## JET6. External source face, if it is present

The after-birth hypothesis avoids a further trace; it must not be erased
if a test interval includes the literal first product sources. For a
time-density source, let B denote its original incoming marked measure,
and let A_src be the convolution of its total g-weighted mass. Its
additional entropy-defect source is exactly

    S_A=integral k_epsilon(y-x)g(v)
                             D_eta(Z_A|m_A) dB.         (JET13)

For convex eta this incoming source is nonnegative. The comparison
between U and I satisfies

    |S_U-S_I|
       <=C_eta [delta_src,epsilon
                                +A_src d_epsilon/p],   (JET14)

where delta_src,epsilon is the genuine incoming convolution of g|U-I|.
The second term is the same unpaid ordinary-posterior-to-source trace
as BWT25. Native literal source fidelity pays the first term only;
an independent A_src/p or comparable trace estimate is needed for the
second. Atomic source times additionally require their exact temporal
jump-face identities.

No source measure is substituted for the same original ordinary law
in JET11. On JET1's after-birth strip JET13--14 are absent.

## JET7. Precise scope of the entropy upgrade

The theorem is a quantitative native weak-transfer statement for all
FIXED smooth joint entropies, proved through their full algebra. It is
stronger in test class than the single bilinear identity but supplies
no sign for the symmetric transport Hessian contraction. Convexity gives
positive jump Bregman sources; it does not make the transport matrix
positive semidefinite.

In particular, a singular logarithmic entropy, a fitted family whose
derivatives diverge with epsilon or j, an arbitrary multiplier of the
BWT distribution, or a separate carrier summand would each require a
new estimate. The theorem does not pay the native noisy spatial debit
D_(theta_j,epsilon) and does not close the target Holder estimate.

## Sources and provenance

- BWT v1, `challenge_two_color_pressure_and_uniform_native_weak_current_transfer.md`,
  blob `3c8efae762f1364800c55472b0080414348be039`: same original-law setup,
  native fidelity and full-mark work, physical flux split, exact source
  trace and fixed negative norm. Its independent Fourier audit is
  `fourier_audit_two_color_uniform_native_weak_current_transfer.md`,
  blob `d5efc86e2a0cbd22027762ed196ffa731610b87b`, NO_GAP_FOUND.
- BPA v2, `challenge_full_tail_bounded_coordinate_pressure_anomaly.md`,
  blob `ab4a901b59b43e2b6a51d6d3433ecdd8a5466f4a`: full-tail bounded-coordinate
  chain rules, potential and physical moment estimates.
- APC v1, `challenge_actual_product_birth_mixed_current_cancellation.md`,
  blob `1f81c87bb7bae344c38c064ce73ea683d9b23600`: actual positive-age,
  positive-blur product-birth cancellation of the symmetric mixed terms.

The new step relative to BWT is JET9--10 and its use in the complete
joint-entropy chain rule. No independent posterior multiplier principle
is inferred from a weak norm.
