# Actual amplified Euler mass concentrates on quadratic-envelope contacts

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **WCL37**.
Status: proved quantitative same-law, same-Euler-weight localization.
It does not assert a full-space pointwise asymptotic for the negative-power
backprojection or a complete selected-current bound.

## 1. Exact inputs and notation

Use NPR37,
`potential_native_polynomial_base_and_hopf_lax_rates.md`, exact
`f4f9911ab892b00430116eb2e4d469c0ef4f462a`, and its explicitly read PBO
source `5df855a7c457bcaa7dc56f69e56139f3951b4044` with full audit
`2f89684ef0f60cac547691faa456b064bbc3ffe0`. The proof below uses PBO's
actual phase-ball lower bound only at centers in the fixed native cap
support. BRH37, exact `3f6f2d6eb3dfa164570f1538d93228dfdcc96fff`, audited
at `8b3b55c16a2cf36b6f9eef8397162c37833677eb`, supplies the exact old-output
disintegration used here.

Fix a positive elapsed-time band of an actual conservative law, with
uniform even full-stable row bounds and compact initial phases. Let
`mu_p` be its mass-one marginal; the selected law may depend on p.
Fix one native classical feature `u`, with compact support, `0<=u<=1`,
bounded first phase derivatives and positive maximum. Fix c>=2. These
data, a closed positive observer-age band and the positive matrix bounds
for Sigma are all chosen before p. Uniformity in physical time is
permitted when the displayed bounds are uniform.

Write n=2d, `K_p=K_(p Sigma)`, and define

    b=-c log u, with b=+infinity at u=0,
    Q_Sigma(x)=|x|_(Sigma^(-1))^2/2,
    I(y)=inf_z [b(z)+Q_Sigma(y-z)],
    V(z)=sup_y [I(y)-Q_Sigma(y-z)].                       (C1)

The symbol V denotes the dual envelope, not a velocity or the cap height.
If `psi=b+Q_Sigma`, the exact convex-duality formula is

    V=psi**-Q_Sigma <= b.                                (C2)

Indeed `I(y)=Q_Sigma(y)-psi*(Sigma^(-1)y)`, and substitution into
the supremum gives C2. The extended lower-semicontinuous function psi
is proper and bounded below. At every active source, V is finite and
nonnegative: the upper bound is b, and the choice y=z gives `V>=I>=0`.
Set `Delta=b-V>=0` on the active set.

The exact finite-p quantities remain

    g_p=u^(c/p), A_p=K_p*(g_p mu_p), P_p=K_p*mu_p,
    R_p=A_p/P_p, B_p=K_p*(R_p^(p-1)),
    dC_p(z)=g_p(z)B_p(z)mu_p(dz),
    Q_(p,y)(dz)=K_p(y-z)g_p(z)mu_p(dz)/A_p(y),
    dPi_p(y,z)=P_p(y)R_p(y)^p dy Q_(p,y)(dz).             (C3)

Tonelli gives exactly `C_p=Pi_p` projected to z and
`C_p(1)=int P_p R_p^p<=1`. No different prior, independent copy, or
posterior action estimate is inserted.

## 2. A global lower bound needing only compact-center actual support

There are fixed-stage constants C_0,C_1>0 and the PBO exponent Q>0 such
that for every output y and sufficiently small p,

    A_p(y)>=C_0 p^(Q-n/2)
                  exp[-I(y)/p-C_1(1+|y|^2)].             (C4)

To verify this, choose a minimizer z_y in C1. Such a minimizer exists
in the fixed compact cap support; b tends to infinity when u tends to
zero. Testing at a fixed point of positive u gives

    I(y)<=C(1+|y|^2),  u(z_y)>=exp[-C(1+|y|^2)].          (C5)

Let L_u be the fixed global Lipschitz constant of u. A ball of radius

    r_y=a p u(z_y)/(1+L_u+|y|)                            (C6)

with a sufficiently small fixed positive a lies in the region
`u>=u(z_y)(1-Cp)`. On this ball, both the change of b and the change of
the Gaussian quadratic cost are bounded by Cp. PBO at the compact
center z_y gives actual mass at least `c r_y^Q`. Integrating the
Gaussian over that ball, then using C5, proves C4; the harmless factor
`(1+|y|)^(-Q)` is included in the displayed exponential. All constants
may depend on the fixed field and positive-time/positive-age bands.

This lower bound remains valid at arbitrarily distant outputs. It does
not use a polynomial lower bound for the base at those outputs, and it
does not assume that maximizing outputs for V remain in a compact set.

## 3. Exact joint gap and quantitative weighted localization

Define the nonnegative old joint cost gap

    G(y,z)=b(z)+Q_Sigma(y-z)-I(y).                         (C7)

It satisfies `G(y,z)>=Delta(z)` for every y by the definition of V.
For any delta>0 the conditional numerator on `G>=delta` is at most
`C p^(-n/2) exp[-(I(y)+delta)/p]`, because mu_p has mass one.
Dividing by C4 gives

    Q_(p,y){G(y,z)>=delta}
       <=C p^(-Q) exp[-delta/p+C_1(1+|y|^2)].             (C8)

For every fixed `0<s<min(sigma,1)`, the actual full-stable law has a
uniform phase s-moment on the bounded calendar interval. This follows
from the usual truncated-jump maximal estimate for an even bounded
stable row, followed by `dX=V dt`; equivalently one may use the bounded
s-Lyapunov estimate in SOT37,
`d418cd5798f6a1f0a6691f8da88c389fc3e86a41`, independently audited at
`519db21417eb1b9729cae9a1946066ece65510b8`.
The fixed terminal shear and the covariance `p Sigma` preserve a uniform
such moment. Hence the actual output base obeys

    int_(|y|>R) P_p(y)dy <= C_s R^(-s), R>=1.            (C9)

The output marginal of Pi_p is bounded by P_p. Integrate C8 over
`|y|<=R` and use C9 outside. Choosing
`R^2=delta/(4 C_1 p)` and enlarging the fixed lower threshold on
delta/p if necessary gives the actual weighted estimate

    Pi_p{G>=delta} >= C_p{Delta>=delta},
    Pi_p{G>=delta}
       <=C p^(-Q) exp[-delta/(2p)]
                                 +C_s(p/delta)^(s/2),   (C10)

for `delta>=C_2 p`; the right side can always be replaced by its minimum
with one. The first displayed inequality is only the set inclusion
`Delta>=delta => G>=delta`, with their exact marginals.

For example, for every fixed `0<a<1`,

    C_p{Delta>=p^a} <= Pi_p{G>=p^a}
                  <=C_s p^(s(1-a)/2)+O(exp[-p^(a-1)/4]). (C11)

Integrating the distribution bound yields the useful genuinely weighted
cost estimate

    int min(G,1)dPi_p <= C_s p^(s/2),
    int min(Delta,1)dC_p <= C_s p^(s/2).                  (C12)

For this last step split at
`delta_0=2(Q+2)p log(1/p)`. The interval below delta_0 costs delta_0;
the exponential term above it is O(p^3); and
`p^(s/2) int_(delta_0)^1 delta^(-s/2)d delta <=C_s p^(s/2)`.
Here s/2<1, and `p log(1/p)<=C_s p^(s/2)` for small p.

Every occurrence of C_p and Pi_p is the literal old amplified Euler
measure. Thus C10-C12 do not substitute an unweighted own-height budget
for a posterior-weighted quantity. Unbounded outputs have been retained
through the actual moment estimate, rather than silently truncated.

## 4. Contact geometry and its exact limitation

At a true active contact `b(z)=V(z)`, the receiving comparison is

    exp[(b(z)-b(z+h))/2]
                  <=exp[(V(z)-V(z+h))/2]                 (C13)

whenever the receiving feature is positive; a zero receiving feature
has left side zero. For VSL's `v=u^(c/2)`, this is precisely the limiting
comparison between the actual receiver ratio and the dual-envelope
ratio. It uses the full true receiving feature.

At an active differentiability point of b that is also a contact,
`psi**` has the supporting gradient of psi. The contact can therefore
be exposed at the finite output `y=z+Sigma grad b(z)`. This statement
does not give a uniform bound near the zero-feature boundary, where the
logarithmic gradient can be large. C10-C12 did not need such a bound.

Neither weighted contact localization nor C13 by itself proves a
pointwise asymptotic for B_p at both physical receivers. In particular,
one cannot replace

    T_h(z)=[B_p(z)/B_p(z+h)]^(p/(2-p))

by the right side of C13 merely from weak concentration of Pi_p.
Negative powers can amplify rare conditional events. The root's separate
polynomial source-price argument addresses a finite-p one-sided ratio
comparison directly; it is not assumed in C1-C12.

Finally, the rate p^(s/2) here is not declared to be an admissible
complete-current defect in DGO. It is a weighted contact cost, and a
current estimate must still account for all physical marks, the signed
source constraint, actual row selection and the remaining paired means.
