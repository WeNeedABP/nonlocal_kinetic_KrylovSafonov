# Independent audit of harmonic reset cancellation and the polynomial floor

Date: 2026-11-16 UTC. Auditor: `/root/fourier_contrast`.
Verdict: **NO_GAP_FOUND at the two notes' expressly stated scopes.**

The targets are frozen HRC26 version 2,
`notes/native_harmonic_reset_transport_cancellation_and_reference_payment.md`,
blob `0a12c595b610ba8856590a6c7d8e90faf0b50009`, and PRS26 version 1,
`notes/native_polynomial_recent_width_and_logarithmic_floor_schedule.md`,
blob `f795b041744fb99fed787de03aaf71b4697ff87d`.

I read both complete targets, GDC26, PCF26, GAC version 2, RPI and HVR
version 1. I independently reconstructed the identities and the rate
calculation below. My earlier full audits of GPE/GWT and ACP/WAC provide
the precise reference trace and actual-parent premises used here. This
audit does not assert the missing actual cross-propagator or the full
velocity-dependent HVR loss-test interface.

## 1. Multiplication by the same harmonic field has the stated signs

Write `D=partial_t-(A^g)^*`. The parent evolution and time-independent
reset projection give

    DB=-C,       DB_I=-C_I,
    C=[(A^g)^*,Pi]mu.

For a smooth compact test phi, direct duality gives

    <D(UB),phi>
      =-<C,U phi>
        +<B,phi(partial_t+A^g)U+Gamma_Q(U,phi)>.

The common harmonic equation therefore implies

    D(UB)=-U C+C_B^U,
    D E_B=C_B^U-U C+C_I.

This is HRC5. In particular `U C` is multiplication of a distribution,
so the derivative in its transport part acts on `U phi`. Treating it as
a coefficient times a flux without that derivative would be wrong. The
displayed identity keeps that derivative. Neither transport nor the
canonical first-order natural drift produces a separate carré-du-champ
term; all jumps contribute exactly the full `Delta U Delta phi` form.

The classical-stage localization and full-tail product rule are the
same as in the declared NLA/HVR setup. No quantitative derivative bound
for U or the coefficient is used in HRC's subsequent estimates. The
algebra is broader than sigma<1, while the reference estimates below
are explicitly restricted to dimension one and 0<sigma<1.

Integrating the exact equation against the actual causal propagator
gives

    R^g[U C-C_I]=R^g C_B^U-E_B(t)+(Q^g_(0,t))^*E_B(0).

The actual conservative propagator contracts signed total variation.
Thus HRC6's endpoint payment follows from the literal product receiving
fidelity and the separate initial receiving fidelity. There is no
extra history-dependent source gate in the parent evolution equations;
such a gate would generate its own evolution terms. The target states
this restriction explicitly.

## 2. Ground conjugation and the killed reference equation

The dual of

    A^g F=g^(-1) A_q(gF)-V_g F

is

    (A^g)^*(g e)=g A_q^*e-g V_g e.

Consequently HRC5, divided by g, is

    (partial_t-A_q^*+V_g)e_B
                       =(C_B^U-U C+C_I)/g.

Since A_q and A0 have exactly the same kinetic transport, solving for
the combined commutator gives

    (U C-C_I)/g
      =C_B^U/g-(partial_t-A0^*)e_B
                           +(L_(q-a0)^*-V_g)e_B.

No unestimated spatial current occurs in this rearrangement. The
remainder is a literal product amplitude

    e_B=(1/a_*) sum_i m_i(dx)r(v)(U-i)dv,

not the evolved signed cross distribution in GDC12. That distinction
is necessary for the subsequent reference estimates.

For the killed reference convolution R_(0,k), direct integration by
parts gives

    R_(0,k)[(partial_t-A0^*)e_B]
      =e_B(t)-exp(-kt)S_t^*e_B(0)-k R_(0,k)e_B.

Thus the last source in HRC14 is indeed
`(L_(q-a0)^*-V_g+k)e_B`. The plus sign and the presence of `k e_B`
are both required. The note neither omits this source nor charges it
only at its unweighted mass.

## 3. The sender-amplitude trace is a valid use of GPE/GWT

Set delta_r to the r-weighted literal product error. The complete
Student tail calculation in GDC gives

    delta_r <= C delta_g^kappa,
    kappa=sigma/(1+2sigma),

at fixed finite source mass. It applies separately to the initial
error if an unweighted initial estimate is desired; HRC's endpoint
estimate below avoids that unnecessary tail loss.

For the coarse marks of `L_(q-a0)^*e_B`, Cauchy--Schwarz with the
reference mark measure uses the source amplitude
`(q-a0)(U-i)/a_*` and receiver r. Its square integral is at most

    C rho^(-sigma) delta_r,

because `|U-i|^2<=|U-i|`, the coefficient is bounded, and the full
annular stable mass is O(rho^(-sigma)). The dual trace only needs a
square-integrable amplitude paired with `Delta phi`; it does not
require that this amplitude itself be an increment `Delta U`.
The receiver r is bounded, and the actual parent mass and source
rate are structural. GPE/GWT therefore give exactly
`C rho^(-sigma/2) sqrt(delta_r)`.

On fine marks the bounded label `(q-a0)(U-i)` is an arbitrary
first-difference label. PCF's estimate applies without a false even
pairing and gives

    C rho^((1-sigma)/2) sqrt(log(e/rho)).

It uses the same actual parent's stopping-clock bound, and retains
every velocity tail. Taking rho=delta_r proves HRC10. In the zero
error case, first use a positive cutoff and then let it decrease.

The potential term has bounded product envelope and total mass
O(delta_r). Combining its WAC block bound
`C N^(-1/2)(log(eN))^(3/2)` with the direct small-mass Fourier bound
`C sqrt(N)delta_r` gives HRC11. The coarse/fine dyadic split is the
same legitimate Plancherel split as in GDC. Since sigma>0 is fixed,

    sqrt(delta_r)(log(e/delta_r))^(3/2)
      <= C delta_r^((1-sigma)/2)sqrt(log(e/delta_r))

for small delta_r. GDC pays the separately ground-divided cross
source. Combining the three terms with the Student conversion gives
HRC12, with

    p=sigma(1-sigma)/(2(1+2sigma))>0.

The bounds are for the declared constant reference after the source.
They do not estimate the first term of HRC6 under the actual future
propagator.

## 4. Terminal ground weights pay the endpoint terms linearly

The Student ground obeys `A0 g<=C g`, with no spatial contribution.
Positivity and the bounded-function semigroup identity imply

    S_h g<=exp(Ch)g.

Thus

    ||proj_x g S_h^*e_B(0)||_TV
      <=int S_h g d|e_B(0)|
      <=C_H ||E_B(0)||_TV.

The unpropagated term is exactly `g e_B=E_B`. Integration over the
fixed horizon proves the linear weighted endpoint bound HRC13.
An atomic initial spatial measure is accordingly kept as a small
measure; it is not declared an L2 density near age zero.

For the killed extra term, Tonelli and the same positive bound give

    int_0^H ||proj_x g k R_(0,k)e_B(t)||_TV dt
      <=C_H int_0^H ||E_B(s)||_TV ds,

because the exponential age density has mass at most one. This is
uniform in k, including k=0. The extra damping also preserves GPE's
Schur majorants. In the localized age-Fourier proofs, its derivative
factors are powers of `k b` times `exp(-c k b)` and are bounded
uniformly. Hence the unmultiplied HRC14 estimate is uniform in k.

The additional outer factor k required by HVR is not free: it still
multiplies both HRC12 and HRC13. The note states this remaining rate
and the separate loss-test compatibility obligation correctly.

## 5. The deterministic polynomial schedule pays all asserted rates

PRS uses one d-dependent h, fixed along each whole characteristic and
chosen before classical/exit limits. RPI3 and its proof of RPI18 give,
for any such h<=tau_min, the fine error `C h/tau_min`; they do not
require the older sufficient formula for h. GAC requires only a
divergent reciprocal amplification integral and an admissible common
floor, not a prescribed growth rate of that floor.

With p0=min(p,1/4), the proposed exponents are

    b=p0/2,  c=p0/[8(M+2)],  epsilon=p0/8.

The crossing threshold tends to infinity, and G is continuous and
finite on every compact interval. Therefore both alternatives in
`Z_d=min(c log(1/d),Z_cross(d))` tend to infinity. Also

    G(Z_d)<=d^(-epsilon),  tau_min>=d^c,
    h=d^b<=tau_min^2,

since b>2c. This one choice applies to every horizon and birth fiber.

The fine-budget perturbation is at most `C d^(b-c)`. Its amplified
physical counterpart is at most `C d^(b-c-epsilon)`, whose exponent
is positive. Harmonic replacement costs are `C d Z_d` and
`C d Z_d G(Z_d)`; the optional older error costs
`C d^(1/2-epsilon)`. Each tends to zero.

For the conditional new signed-ledger error, the amplified bound is

    C d^(p-b-cM-epsilon)[log(e/d)]^A.

Indeed

    b+cM+epsilon
      =p0[5/8+M/(8(M+2))]<3p0/4<=3p/4,

so the remaining power is strictly positive. A finite list of such
errors and additional fixed logarithmic powers is handled exactly
as stated. Finally, reciprocal divergence and Z_d tending to infinity
imply `H_G(Z_d)->infinity`, which is all the averaging argument uses.

The order is essential: fix d, its floor and h; remove finite-stage
errors; then send d to zero; for a merely tight A-clock first keep
GAC's horizon cutoff K fixed and only afterward send K to infinity.
The target preserves this order and does not conceal a 1/h clock
inside a supposedly fixed structural constant.

## 6. Verdict and remaining gate

HRC proves an exact combined-commutator cancellation, a low-order
constant-reference payment by an L2 density plus a small weighted
measure, and a correctly retained killed-age term. PRS proves a
conditional rate-compatibility lemma. Neither establishes the actual
source-minus-square inequality. In particular:

- the actual propagated product cross source in HRC6 is unpaid;
- the full velocity-dependent current loss is not a spatial test;
- a weak reference error is not automatically a nonnegative error
  measure in GAC's signed ledger;
- the immutable-bit reset source and uniform tightness of the
  remaining actual A-clock must still be proved.

Within these explicit restrictions, no gap was found in either frozen
target. This audit does not upgrade their scope to target regularity.
