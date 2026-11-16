# Independent audit of the two-color full-tail weak-current transfer

Date: 2026-11-16 UTC. Auditor: /root/fourier_contrast.
Candidate: ../notes/challenge_two_color_pressure_and_uniform_native_weak_current_transfer.md,
BWT v1, exact blob 3c8efae762f1364800c55472b0080414348be039.

Verdict: **NO_GAP_FOUND at the stated complete signed-current,
fixed smooth-test, same-original-population scope.**
This is an internal mathematical reconstruction, not formal verification.
The auditor did not participate in the BWT derivation.

The exact source and source/reset faces were read in full. Supporting
BPA v2 was read, and this auditor had independently reconstructed its
v1. NLA v2 was read in full through the harmonicity, original/natural
prefix comparison, full energy, and literal source identities used
here. Exact bindings:

- BPA v2: ab4a901b59b43e2b6a51d6d3433ecdd8a5466f4a;
  BPA v1 audit: 58bb6ba8916a57dabae6a81252530c78b07836ba.
- NLA v2: research/2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md,
  a0b78dd9cf86ae5c47327a3028c7754b878fd8e9.

## 1. The weighted original law and the legitimate chain rules

The measure is dt g(V_t)dP under the ORIGINAL law, including the
immutable cohort label I and every later jump. It is not a killed
law, a spatially restricted component, or a new nonlinear fit.
For a bounded smooth test F, the original weighted Ito identity is

    d/dt E[g(V_t)F(t,X_t,V_t)]
      =E[g{(partial_t+v partial_x+L^g)F+V_g F}].

The algebraic L^g contains the canonical small drift; evenness is
only asserted for the original row. On the prereward strip the
SAME NLA field U satisfies (partial_t+v partial_x+L^g)U=0.
The immutable I has zero time/transport/jump change. Therefore
both fields have weighted first-moment source V_g A, with A=U,I.

The full-tail bounds for g, |v|g, V_g, L^g beta, and Gamma_g beta
come from BPA. No first unweighted velocity moment is added.
For a finite cohort mixture the constants retain its total mass,
as already stipulated in BPA1; native normalized masses are structural.

At a fixed positive Gaussian observation scale all moment convolutions
have local time absolute continuity. U's mixed source has an L1 time
bound by its assumed full energy and Cauchy--Schwarz. The positive
denominator p is continuous and bounded away from zero on compact
time/output sets. Thus quotient/product rules hold locally, or follow
after time mollification. The resulting products are distributions;
their global L1 integrability is not silently assumed.

## 2. Reconstruction of the complete mixed current

Write raw moments m_A=p u_A, m_beta=p b, and m_Abeta, with
raw fluxes j_A, j_beta, j_Abeta. Then

    C_A=m_Abeta-p u_A b,
    J_A=j_A-u_A j,
    J_beta=j_beta-bj,
    F_A=j_Abeta-u_A j_beta-b j_A+u_A b j.

For arbitrary moment source densities c_0,c_A,c_beta,c_Abeta,
direct differentiation gives

    partial_t C_A+partial_y F_A
        +J_A partial_y b+J_beta partial_y u_A
      =c_Abeta-u_A c_beta-b c_A+u_A b c_0.          (A1)

The weighted product rule supplies

    c_Abeta=E[k g{A L^g beta+Gamma_g(A,beta)+V_g A beta}].

Inserting this and c_A=E[k g V_g A] into (A1) gives BWT8 exactly:
the first source is (A-u_A)L^g beta, the potential source is
V_g(A-u_A)(beta-b), and the full bilinear source is Gamma_g(A,beta).
For I that bilinear source is exactly zero. There is no factor two
missing in the mixed product rule.

The covariance transport is the WHOLE sum
J_A partial_y b+J_beta partial_y u_A. The proof supplies no estimate
for either summand separately.

## 3. Reconstruction of the variance current

Likewise

    pi_A=m_(A^2)-p u_A^2,
    K_A=j_(A^2)-2u_A j_A+u_A^2 j.

The product rule gives

    partial_t pi_A+partial_y K_A+2J_A partial_y u_A
      =c_(A^2)-2u_A c_A+u_A^2 c_0
      =E[k g Gamma_g A]+E[k g V_g(A-u_A)^2].        (A2)

For U, the equation for U^2 has precisely one full Gamma_g U.
For I both the immutable square and jump square remain unchanged.
Thus BWT9 and its factor 2 are correct.

## 4. Uniform weak transfer and the full velocity tails

Let d(t,y)=E[k g|U-I|] and delta=integral d. Under the ONE posterior,

    |u_U-u_I|<=d/p,
    |C_U-C_I|<=C d,
    |pi_U-pi_I|<=C d.

These follow from the covariance linearity in U-I and from
|U^2-I^2|<=2|U-I| for fields in [0,1].

Every flux difference expands into terms bounded by a constant
times p E[|V||U-I||Y] or
p E[|V||Y]E[|U-I||Y]. Splitting V at R>=1 gives

    sum of the three flux-difference L1 norms
                     <=C[R delta+M|J| R^{-sigma}],          (A3)

where M is the finite original cohort mass. The second product is
handled by the same split: its tail multiplier E[|U-I||Y] is at most
one, and its bounded-velocity contribution is at most R d. No
conditional independence is used. BPA's pointwise tail payment
sup_{|v|>R}|v|g(v)<=C R^{-sigma} is exactly what makes (A3) valid.

Optimizing R, and using R=1 for large delta, gives
C(delta^{sigma/(1+sigma)}+delta) at fixed M,J. The non-energy
mixed-source difference is O(delta). The actual full bilinear
source obeys

    integral E[g|Gamma_g(U,beta)|]
       <=sqrt(W) sqrt(integral E[g Gamma_g beta])
       <=C sqrt(W).

Subtracting (A1) for U,I and integrating against a compact C1 test
with bounded value and first time/output derivatives proves BWT15
UNIFORMLY over every epsilon>0. Subtracting (A2) proves BWT16,
where the square source is W rather than sqrt(W).

The uniformity does not require a uniform derivative norm of U,
p, or the posterior. It does require the stated test class. A
posterior logarithm, posterior derivative, moving cutoff with an
uncontrolled derivative, or absolute current cannot be inserted
into this weak bound without a further estimate.

NLA's original/natural prefix multiplier is bounded above and below
after retaining g(V_t): its only additional factor is a bounded
exponential of the bounded potential. Thus its same-law fidelity
and full natural Gamma energy imply delta+W<=C d_j on this
after-birth prereward strip, with the original order retained.

## 5. Bit readability and the decoder debit

For a Bernoulli posterior u,

    E[|I-u||Y]=2u(1-u),    E[(I-u)^2|Y]=u(1-u).

Consequently both the mixed covariance and the non-energy mixed
remainder are LINEAR in q_epsilon=p u(1-u), not merely its square
root. The same R split gives the three bit flux bounds with
e_epsilon=integral q_epsilon. Testing (A1)--(A2) then gives BWT20.

If I is readable from (t,X_t) under this exact population, continuous
bounded predictors are dense in the finite weighted spatial L2
measure. Uniform continuity of each approximating predictor,
followed by epsilon decreasing to zero, proves e_epsilon->0.
This argument makes no assertion that beta(V_t) is readable.

For the native prelimit predictor theta_j, conditional least squares
gives

    e_epsilon <= E[g|I-theta_j(t,Y)|^2]
       <=2 d_theta+2 E[g|theta_j(t,X+epsilon Z)
                                  -theta_j(t,X)|^2].

This is BWT22. Ordinary fidelity does not estimate its last term.
Choosing a new tiny epsilon after each classical index is not a
permitted substitute for the fixed native observation order.

## 6. Exact first-product source face

At a genuine product birth, the weighted mass, bit mass, beta moment,
and bit-beta moment sources are respectively

    A_src, B_src, beta_* A_src, beta_* B_src.

Applying the source part of (A1) yields exactly

    (beta_*-b)(B_src-u A_src).

It has no fixed sign. A positive fresh beta variance does not enter
this mixed equation.

Replacing I by the true receiving U changes the centered source by

    integral_source [(U-I)-(u_U-u_I)](beta-b).

Its absolute value is bounded by a constant times

    delta_src,epsilon + A_src d_epsilon/p.

The second term is indeed an ordinary-posterior-to-source trace.
There is no legitimate reduction to ordinary delta without extra
control of A_src/p. The candidate expressly retains this obligation.
It also correctly restricts the displayed differential birth
calculation to a birth-time density; atomic birth faces require
their true jump-product terms.

## 7. Repeated reset algebra and its scope

For the original finite product channel
J(v,du)=g(v)r(u)du, with r a probability density, direct algebra gives

    L_J g/g=a_*-g(v),
    L_J^g F=a_*[integral F(u)eta(u)du-F(v)].

Thus its conservative natural reset leaves p and p_I unchanged,
and has beta and bit-beta moment sources

    a_*(beta_*p-m_beta),
    a_*(beta_*p_I-m_(I beta)).

Their centered combination in (A1) is exactly -a_* C_I.
The incoming product half has zero centered mixed contribution;
the outgoing half supplies the damping.

For beta variance the exact source is

    a_* p[Var_eta(beta)+(beta_*-b)^2]-a_* pi_beta.

For binary spatial variance it is zero, since both spatial color
masses are unchanged by the conservative reset. This remains true
for every differentiable function of those two masses. The
additional original endpoint-weighted potential a_*-g(v) is still
present; its mixed and binary-variance contributions are O(q_epsilon).
The candidate distinguishes these two statements correctly.

## 8. Audit conclusion and the unresolved implication

The weak transfer BWT15--16, the binary-linear bounds BWT18--20,
the exact decoder debit BWT22, the genuine source face BWT24--25,
and the conservative reset identities BWT27--28 all reconstruct.

The result transfers a COMPLETE SIGNED native current and retains
the full original law and velocity tails. It does not control
J_I partial_y b separately, supply a one-sided bound for
J_beta partial_y u, pay the ordinary/source trace, or prove the
native fine-observation debit. Those remain actual mathematical
obligations. No target resolution follows from this audit.
