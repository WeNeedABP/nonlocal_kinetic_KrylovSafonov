# Independent audit of the weighted finite-mark sublinear current

Date: 2026-11-17 UTC. Reviewer: `/root/material_time`.
Identifier: **AWFD28**, version 1.
Verdict: **NO_GAP_FOUND in the stated auxiliary results and limiting scope.**
This is an independent written mathematical audit, not formal verification.
The unrestricted target remains unresolved.

## Exact source and relevant dependencies

The audited frozen source is
`../notes/product_weighted_finite_mark_sublinear_current.md`, WFD28 v1,
Git blob `545381dd1254d0f655763ce4c9d4eab0ecba59da`.
The review read and reconstructed the relevant arguments of SLP v2,
blob `a5d0e9798b7d8e8057903733d72a059622422968`; FJL,
blob `7b4cfd3d0219ede91650e08e6b8a9e1a28367142`; and TCH27 v2,
blob `23c4a61bf3d7e1a924e3880cc9b2c9ed1e13631a`.
The same-window PBC28 local identity was checked directly in its
Section 2. The reasoning below concerns the exact source bytes above.

## 1. Finite-edge minimization and sharpness

Write `r=p/2`, `c=r(q_0+q_1)`, `x_0=exp(u+v)`,
`x_1=exp(u-v)`. Direct substitution into WFD1 gives

    B/c = rho A(v) exp(-(1-p)u)
             +(1-p)B(v) exp(u)-(2-p),

with the source's A and B. Minimizing the first two terms in u gives
exactly `(2-p)[rho A B^(1-p)]^(1/(2-p))`. The constraint
`p<=2lambda/(lambda+Lambda)` is equivalent to
`|theta|<=1-p`. Hence both logarithms used in the source are convex,
and their weighted sum has value and derivative zero at v=0.
This proves WFD2 for every rho>0. At the ellipticity endpoint one
logarithm can be linear; positivity and the minimization remain valid.

For rho=1 and p above this threshold, the extreme labels give
`theta>1-p`. A sufficiently negative v makes the coefficient of
exp(u) negative. Letting u tend to infinity makes the source remainder
tend to minus infinity. Thus the sharpness statement is correct for
this pointwise source remainder. It proves no sharpness assertion for
an integrated pair sum, a different potential, or the target PDE.

## 2. Exact weighted finite-mark ledger

Holding the latent labels fixed, differentiate
`L_w=int w sum_i N_i R_i(P)` under the same self-adjoint J_e acting on
both P_i and N_i. Move J_e off N_i in the term that remains after
subtracting the derivative from twice the physical current. For one
oriented edge the coefficient of N_i at its original source is

    w' R_i(P')-w R_i(P)
                  -w sum_k R_ik(P)(P_k'-P_k).

Using homogeneity of degree p gives WFD1 after dividing by wR;
the two orientations have exactly the factor 1/2 in WFD5. In particular,
the receiver weight occurs in the first term, while q_i stays at the
source. No receiving-row symmetry has been used. Applying WFD2 and
adding the orientations gives WFD6 with the stated sign and coefficient.

For `Hess(log w)>=-A Id`, Taylor's lower bound at the source and the
arithmetic mean of the two exponentials imply

    J_e(w^gamma)/w^gamma
       >= exp(-gamma A |e|^2/2)-1
       >= -min(gamma A |e|^2/2,1).

This is a lower-Hessian estimate, and its sign is correct. Since
`c<=pLambda`, the resulting full paired source integrand is bounded
below by the WFD9 majorant pointwise in y. Arbitrarily large receivers
are included, without a weight-translation or latent-moment bound.

## 3. Stable marks and the extended-integral interpretation

For every bounded-time free-coordinate map L_s,

    int min(a |L_s z|^2,1) |z|^(-d-sigma) dz
       <= C_(d,sigma) a^(sigma/2) ||L_s||^sigma,

by replacing |L_s z| with ||L_s|| |z| and splitting the radial integral
at `(sqrt(a)||L_s||)^(-1)`. The zero cases are interpreted directly.
The estimate is finite for exactly the stated range 0<sigma<2 and
uses both the actual small-mark compensation and the full large tail.

The relevant integrand is the SUM OF THE TWO ORIENTATIONS before
integration in the stable mark. Individual oriented-edge negative
parts can have a linear small-mark term and need not be separately
integrable when sigma>=1. WFD5--10 use the paired integrand, so the
source's claimed negative-part control is valid. Adding its pointwise
integrable majorant yields a nonnegative measurable integrand; expanding
symmetric annuli therefore defines the combined defect in
`[-C E_w,+infinity]`. This does not subtract two infinite currents.

On a fixed positive Gaussian covariance floor and a bounded mark
annulus, the source's finite pairings are justified without a latent
moment. Indeed a Gaussian convolution shift ratio is a conditional
expectation of an exponential of the original Gaussian noise; Jensen
bounds every fixed positive power under its own marginal. Reverse
ratios are treated after translation. Applying Holder with exponents
r,r,1-p to the two marginal factors and the polynomial reference
weight gives the needed integrability. Derivative pairings use the
corresponding Gaussian polynomial moments. The same argument applies
to bounded same-prior labels. Thus the finite-annulus identity is valid
for the declared weights. The passage to separate full currents still
requires separate convergence, exactly as stated in WFD28.

## 4. Native fine face and independent copies

For total mass M<=1, put `P=P_0+P_1`, `u=P_1/P`. Then

    wR = (P u(1-u))^(p/2) P^(p/2) varpi^(1-p).

Generalized Holder with powers p/2,p/2,1-p gives
`E_w<=B^(p/2) M^(p/2)<=B^(p/2)`. This is a native initial-color Brier
fine face, with the original colored masses intact.

TCH's k-fold construction restricts independent original laws only by
equality of their INITIAL bits, before any conditioning on future
observations. Its unnormalized colored outputs are the products of
the one-copy outputs, so their degree-p affinities factor into
`F=product_j E_j`. The physical block currents and separately
parameterized aligned auxiliary derivatives factor in the same way.
For deterministic `C_j<=C_max` at the SAME original one-copy prior,
Gaussian data processing gives `B_j<=B_max`. Therefore
`F<=B_max^(kp/2)<=B_max` when kp/2>=1, since B_max<=1.
This is pointwise in the original source fiber and time, so its outer
integration does not use Jensen on a power of an averaged Brier risk.
Every fixed-weight error is at most a structural constant times F,
and the sum of the k errors is at most Ck B_max. Original masses,
birth weights, copy count, and separate auxiliary parameters remain.

## 5. Additional local and unweighted statements

The shift

    c0=[2lambda-p(lambda+Lambda)]/[4(1-p)]

is positive for strict p<p_*, smaller than lambda, and leaves positive
shifted labels satisfying the symmetric threshold. The constant-label
physical current is c0 times common J_e evolution of E; its potential
is pc0 E. Concavity of R and preservation of Lebesgue measure by common
J_e evolution give `partial_eta E>=0` in the unweighted integrable
setting. This proves the integrated reserve WFD13. It is not a
pointwise strengthening and carries no free weighted analogue.

The algebra of PBC3 extends to 0<p<1 under the same local integrability
conditions. Set `G=D^(1/2)g`, `D_0=D^(1/2)d`, and
`T=D^(-1/2)Delta D^(-1/2)`, so `||T||<=2kappa`.
Its quadratic bracket is

    -4(1-p)|G|^2-2 G.T D_0-|D_0|^2
       <= -4(1-p)|G|^2+4kappa |G||D_0|-|D_0|^2.

Completing the square proves nonpositivity for p<=1-kappa^2 and
strict negative definiteness below. Scalar extreme labels attain the
matrix contrast, proving sharpness of this quadratic condition. This
check concerns the local quadratic identity, not a general arbitrary-
prior extension of all its separately integrated terms.

## 6. Remaining obligations

No combination of these estimates identifies the continuum of
mark-specific aligned derivatives with a derivative of one bounded
common potential. Stable mark mass is infinite, so summing the bounded
potentials themselves is unavailable. Independent-copy tensorization
pays the native width exponent but does not supply common flow,
covariance boundary integration, true-exit control, changing-label
sources, or posterior-refit denominators. The source retains these
limitations. Accordingly the verdict does not certify a target proof.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
