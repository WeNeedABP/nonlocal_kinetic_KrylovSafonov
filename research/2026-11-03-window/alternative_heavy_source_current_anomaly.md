# Genuine heavy sources can leave a finite or divergent spatial-current defect

Date: 3 November 2026. Author: `/root/alternative_mechanism`.
Status: auxiliary extension and actual constant-row calibration; independent
audit requested. This concerns source-age currents, not a counterexample
to the repository's Holder target.

## HSA1. A boundary of the signed source expansion

SFE was stated with
`max(1,sigma)<gamma<min(2,1+sigma)` so that the two unnormalized currents
converge to the same limit. Its proof actually establishes a larger
range, which is useful to record separately:

    0<sigma<2,     sigma<=gamma<min(2,1+sigma).        (HSA1)

Retain exactly the conservative original pure-jump even-row law, immutable
initial label, bounded initial velocity for weighted LVM, exact spatial
stable copy, seed, and finite source channel of SFE. The channel is

    lambda_0 Gamma_gamma(z)dz,
    Gamma_gamma(z)=c_gamma(1+|z|^2)^(-(d+gamma)/2),

with sufficiently small fixed lambda_0>0 to lie below the original lower
floor. At gamma=sigma the ratio to that floor is still bounded at infinity;
the strict inequality gamma>sigma is unnecessary for admissibility.

The convolution proof of SFE9 also works at gamma=sigma: its far part is
`C|x|^(-d-gamma)<=C|x|^(-d-sigma)`, now with equality of the powers.
The relative approximation and positivity in SFE10--14 are unchanged.
Weighted LVM requires only a source beta moment with

    max(0,sigma-1)<beta<sigma/2<gamma,

which remains finite. A first source moment was not used in that proof.
Thus it is legitimate for the actual fixed-eta currents even when
gamma<=1 and the source first moment is infinite.

Every exponent in SFE22 still tends to zero at a FIXED positive copy
floor: 2-gamma>0, 1+sigma-gamma>0, gamma>0. Consequently HSA1 gives

    lim_(eta->0) eta^(1-gamma)
                     [lambda_0 W_w-W_(eta,w)]
      =lambda_0 c_gamma Gamma_Euler(1+gamma)
                   int_rectangle w D_gamma(p,b).             (HSA2)

All objects and generator normalizations are those of SFE8 and SFE15.
In particular the right side is nonnegative. This statement is the same
normalized asymptotic as SFE21, not a claim that W_eta itself stays bounded.

## HSA2. Critical Cauchy source at every sigma<=1

Suppose 0<sigma<=1 and set gamma=1. The source density

    Gamma_1(z)=c_1(1+|z|^2)^(-(d+1)/2),
    c_1=Gamma_Euler((d+1)/2)/pi^((d+1)/2),

is the unit isotropic Cauchy density. It is a genuine fixed finite channel
inside the sigma-stable lower floor after reducing lambda_0. Its first
moment is infinite, but every beta moment required by weighted LVM is
finite. HSA2 now reads

    W_(eta,w) -> lambda_0 W_w
                     -lambda_0 c_1 int_rectangle w D_1(p,b). (HSA3)

The observed spatial population itself still converges in joint colored
L1 at each fixed positive copy scale:

    sum_i ||n_(eta,t)^i*kappa_tau-lambda_0 mu_t^i*kappa_tau||_1
                                                       =O(eta),

uniformly on the rectangle. Thus convergence of the observed populations
does not by itself transfer their full spatial currents. The exact age
reaction divides the small population difference by eta. In HSA3 its
first-order term survives, and has the displayed definite sign.

There is an exact semigroup explanation. Let C_u be spatial convolution
by the law of uZ for Z~Gamma_1. Then

    hat C_u(xi)=exp(-u|xi|),
    generator(C_u)=c_1 L_1.

The leading ballistic source-age population is

    lambda_0[e^(-t/eta)p(t)
           +int_0^t eta^(-1)e^(-u/eta) C_u p(t)du],            (HSA4)

and similarly for each color. The infinite-lag average is precisely the
Cauchy resolvent `(Id-eta c_1 L_1)^(-1)p(t)`. HSA4 retains the actual
finite physical interval and seed; it is not that infinite resolvent at
t=0. On positive physical-time buffers their difference is exponentially
small. Its first-order generator is c_1 L_1, whose quadratic perspective
derivative is `-c_1 D_1`.

For a general original row, the true-source future error is
`O(eta^(1+sigma)ell^(-sigma))=o(eta)` at fixed ell, by SFE4--6.
The formal refit square is O(eta^2), and the actual L1 remainder makes it
o(eta). The four faces of d_eta are O(eta), while its bulk reaction is
eta^(-1)d_eta. This proves HSA3 without deleting an initial face, invoking
a first velocity moment, or changing the original law.

## HSA3. A subcritical heavy source can make the current diverge

If 0<sigma<1, take gamma=sigma in HSA1. Then

    W_(eta,w)
       =lambda_0 W_w
          -lambda_0 c_sigma Gamma_Euler(1+sigma)
             eta^(sigma-1) int_rectangle w D_sigma(p,b)
          +o(eta^(sigma-1)).                              (HSA5)

If the displayed information debit is positive, W_(eta,w) tends to
negative infinity. This is consistent with bounded source-age information:
its difference from the original information is O(eta^sigma), but its
reaction is amplified by eta^(-1). Each fixed-eta current is a legitimate
finite signed current after the weighted LVM cutoff passage.

The conclusion does not concern a source supported in a bounded ball.
CST's bounded-source result has a different leading spatial increment:
the even source contribution is O(eta^2), and the actual-future error is
O(eta^(1+sigma)). Both are o(eta), which is exactly why CST transfers the
unnormalized current. HSA exhibits the relevance of that moment premise.

## HSA4. An actual admissible law with a strictly positive debit

The defect in HSA3, and the divergence in HSA5, occur already for a
constant original full stable row. They do not require a focusing or
history-dependent coefficient.

Take the isotropic symmetric sigma-stable velocity process of amplitude
A_0>0, initial V_0=0, and two distinct deterministic spatial anchors:

    P(I=0)=P(I=1)=1/2,
    X_0=-a when I=0, X_0=a when I=1,    a in R^d, a!=0.

Let X_t=X_0+int_0^t V_s ds. Its row is a positive constant multiple of
`|z|^(-d-sigma)` and satisfies the complete lower/upper and evenness
hypotheses. Designate the genuine fixed channel lambda_0 Gamma_gamma
inside that row, with gamma=1 for HSA3 or gamma=sigma for HSA5. The
remainder is an independent additive Levy component with a nonnegative
even measure. All designated and undesignated jumps remain present.

At any positive copy horizon tau, the two colored spatial observations
are translates by -a and a of the same strictly positive isotropic
sigma-stable density. Its scale includes both the physical integrated
stable noise and the independent EWR copy. Their posterior b is smooth
and nonconstant. If D_gamma(p,b) were zero, positivity of p and of the
full gamma Levy density would force b(x+z)=b(x) for almost every (x,z),
and hence b would be constant. That would make the two distinct shifted
stable densities proportional; equal mass makes them equal, contradicted
by their Fourier transforms. Therefore

    D_gamma(p(t,tau),b(t,tau))>0

at every point of every fixed positive copy rectangle. SFE15 bounds it
by C ell_tau^(-gamma), so its weighted rectangle integral is finite and
strictly positive.

For this constant-row example the actual cohort identity is even exact:
the genuine source Palm future is the ordinary additive future with one
extra designated source mark. Thus its terminal spatial law is
`mu_t*Gamma_(gamma,t-s)`; SFE5's actual-future remainder is zero. One can
verify this directly by decomposing the original additive Levy process
into its finite designated Poisson channel and independent remainder,
and then using the ordinary Poisson event compensation. This is a
description of the true event-measure disintegration, not a replacement
of the original process by an unrelated forced law.

This example lacks the sharp family's vanishing original-profile energy
and fidelity assumptions. It tests a proposed universal source-age
current transfer only; it is not a bounded classical counterexample to
the target Holder estimate.

## HSA5. Remaining scope

HSA supplies two useful exact distinctions. A Cauchy channel at sigma<=1
has a finite signed current anomaly even at fixed positive spatial blur.
A genuine source with the same tail index sigma<1 can have a divergent
negative current while its observed spatial mass converges. Neither
phenomenon changes the validity of CST for its stated bounded source.

The identity may help identify a necessary tail renormalization in another
age construction, but HSA does not provide an upper bound on the original
W_w, a nonlinear posterior-age identification, or a fine-copy entropy
estimate. No source-age iteration or killing is used. With genuine
killing, its true POST-age removal source would again have to be kept.

Source: `alternative_signed_fractional_source_age_current.md`, frozen
blob `6bfbe0aa1e39929c97734233957dd037f3a72a4e`, independently reconstructed
by `/root/communication` in
`communication_audit_signed_fractional_source_age.md`,
`65bf836130269a96f70f7d718a81abafeb498ca3`. The present note checks the
precise endpoint changes to that proof rather than altering its frozen
statement.
