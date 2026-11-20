# Subscale kinetic Cauchy entropy is integrable even in the adverse auxiliary direction

Date: 2026-11-19 UTC. Author: `/root`.
Status: new auxiliary lemma; independent audit requested. This pays the
SINGLE-DENSITY convex entropy cost of the new kinetic Cauchy observer
without relying on a favorable physical-plus-auxiliary sign. It does
not pay a two-density power perspective or a moving-Bessel carrier.

Complete input:
`duality_kinetic_cauchy_reverse_carrier_budget.md`, frozen blob
`4a9168ad1eb25196cc028315b507eab448b079a3` (KC).
Its elementary polynomial lower bound and translation entropy proof
were read and independently reconstructed. We also use the exact
Gaussian/Bessel sheared ledger, whose receiver and auxiliary direction
are retained rather than replaced.

## 1. Observer and mark directions

Fix 0<sigma<2, p=2/sigma, and a>=1 with the STRICT inequality

    a>1/sigma.                                          (K1)

For h in (0,1], let epsilon=h^(1/sigma). Take either the natural
Gaussian covariance Q_p in the fixed-pair ledger or its positive
combined-matrix diagonal alternative from KC C19. In either case

    Q_h comparable to diag(h^2 epsilon^2 I,epsilon^2 I).

Let K_h be KC's kinetic Cauchy convolution with exponent

    F_h(xi,eta)=int_0^h s^(a-1)|eta+s xi|ds,
    S_h=G_(Q_h)*K_h.                                    (K2)

For ANY finite positive prior mu of mass M, and ANY additional
probability convolution P_h at that fixed h, set z_h=P_h*S_h*mu.
The additional convolution may be a sheared Bessel observation; no
regularity or moment of mu is required. In this note h derivatives
of P_h are NOT included in the claimed payment.

For |s|<=C_*h let L_s be the order-one symmetric stable generator
with phase mark (s w,w). Both signs of s are permitted. Its normalization
is KC's Cauchy measure nu_1(dw)=c_d|w|^(-d-1)dw.

## 2. Two legitimate translation-entropy comparisons

Write e_s(w)=(s w,w). Data processing through K_h, P_h and the original
prior, followed by the Gaussian translation formula, gives

    D(z_h(.+e_s(w)) || z_h)
                  <=C M |w|^2/epsilon^2.                 (K3)

The precision bound uses |s|<=C_*h and the full inverse covariance;
it is uniform in the direction of w. The same bound holds with the
two arguments reversed.

KC C6--C8, instead retaining the kinetic Cauchy kernel and convolving
by the Gaussian and the other positive measures, give

    D(z_h(.+e_s(w)) || z_h)
        <=M[C+N log(1+C|w|/h^a)], N=2d+2.               (K4)

Indeed the inverse kinetic Cauchy dilation sends e_s(w) to
(s w/h^(a+1),w/h^a), with norm at most C|w|/h^a. This is an entropy
comparison; a pointwise relative-kernel estimate is not being assumed.
Again it holds in both orientations.

Each comparison uses the SAME actual prior as a common convolution.
They may therefore be minimized, without changing the dynamics or
conditioning the original population on a future event.

## 3. The complete order-one entropy production

Let eta(z)=(1+z)log(1+z)-z. The nonnegative entropy production of
L_s on z_h is

    D_s^eta(z_h)
      =-int (L_s z_h)log(1+z_h)
      =(1/2)int nu_1(dw)int
          [z_h(.+e_s(w))-z_h]
          [log(1+z_h(.+e_s(w)))-log(1+z_h)].             (K5)

By symmetry this is also the integral against nu_1 of the generalized
relative entropy of the two shifted densities 1+z_h. Adding the same
unit background decreases generalized relative entropy, so K3--K4
bound its integrand. The zero-mass case is trivial.

Split the COMPLETE radial integral at |w|=epsilon. For smaller marks,
K3 gives C M epsilon^(-2) int_0^epsilon dr. For the rest use K4.
The elementary identity

    int_epsilon^infinity log(1+r/H) dr/r^2
       =epsilon^(-1)log(1+epsilon/H)
                           +H^(-1)log(1+H/epsilon)

and log(1+x)<=x prove

    D_s^eta(z_h)
       <=C M epsilon^(-1)
                  [1+log(1+epsilon/h^a)]
       <=C M h^(-1/sigma)[1+(a-1/sigma)|log h|].      (K6)

The constant in the last line absorbs log 2 and all structural
parameters. Assumption K1 ensures epsilon/h^a>=1 for h<=1.
There is no omitted receiving tail. The generalized relative-entropy
form also makes the infinite constant background harmless.

For justification start with bounded positive smooth densities and
finite mark annuli. Every integrand in K5 is nonnegative. K3--K4
provide the finite dominating radial integral, and increasing annuli
and convolution approximation give K5--K6 for arbitrary finite priors.
At positive h the Gaussian convolution supplies all needed derivatives.

## 4. An integrable absolute charge for either auxiliary direction

KC's exact physical commutator for a>1 is

    C_h^C=-h^(a-1)L_h+(a-1)int_0^h s^(a-2)L_s ds,

and at a=1 it is -L_h+L_0. The auxiliary Cauchy generator is
A_h^C=h^(a-1)L_h. For ANY fixed real number q, therefore,

    |int log(1+z_h)(C_h^C+q A_h^C)z_h|
        <=C_q h^(a-1) sup_(0<=s<=h) D_s^eta(z_h)
        <=C_q M h^(a-1-1/sigma)[1+|log h|].          (K7)

At a>1, the total variation of the scalar generator weights is at
most (|q-1|+1)h^(a-1); at a=1 its two coefficients have the same
bound with h^0. In particular q=-1/kappa is permitted. Thus the
useful sheared-Bessel physical-MINUS-auxiliary direction need not
relabel an adverse Cauchy generator as favorable: it can pay K7.

Writing delta=a-1/sigma>0, integration yields explicitly

    int_0^H |Cauchy entropy charge| dh
       <=C_q M H^delta
            [(1+|log H|)/delta+1/delta^2], 0<H<=1.  (K8)

This is a genuine integrable error that tends to zero as H decreases.
The Cauchy tail still gives KC's logarithmic reverse-entropy comparison,
even though its core is now narrower than the Gaussian natural scale.
At the excluded equality a=1/sigma the displayed certificate would
have a logarithmic divergence; no endpoint summability is claimed.

## 5. Scope of the reopening

The old Gaussian-only obstruction to comparing an unsheared fixed
Bessel potential with a sheared one came from exponentially small
Gaussian tails. KC's polynomial observer changes that comparison to
a logarithmic entropy cost. K7--K8 show that this repair's single-density
Cauchy commutator can be paid even in the negative auxiliary direction
needed by the old entropy rectangle.

This does not identify g_h=J_0 S_h mu and z_h=J_(kappa h) S_h mu,
and it does not make their moving-shear evolution a common positive
heat flow. A relative/power entropy still has its exact noncommon
moving-shear terms. The physical finite-matrix flux remains carried
by g_h. The derivative of an h-dependent Bessel numerator or label
must still be retained. No physical entropy balance, source estimate,
or fine-face bound is obtained merely by adding K8 to a formal formula.

The useful new statement is the all-prior absolute single-density
charge K8, compatible with the actual original full generator and
with arbitrarily sheared extra probability observation at each fixed h.
