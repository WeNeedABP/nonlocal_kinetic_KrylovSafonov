# Full velocity covariance after partial Student observation

Date: 2026-11-17 UTC. Author: /root.
Identifier: **PCM27**, version 1.
Status: complete auxiliary derivation; independent audit requested.
The exact kinetic Holder target remains unresolved.

This strengthens and simplifies the covariance part of PPC27. It keeps
the FULL ambient velocity as the affine feature, even though only m
position coordinates are observed. The proof uses an exact marginal of
a full-dimensional Student channel and conditional variance. The
alternative_route worker proposed this shortcut after reviewing PPC27;
the argument and its full-feature consequences are recorded here.

## 1. Exact marginal and a general coarsening lemma

Let P:R^D->R^m satisfy PP^T=Id_m, with 1<=m<=D. Fix b>m and set

    B=b+D-m>D.

Let Z_D have the normalized density c_(D,B)<z>^-B, independently of
the entire physical law. Integration over the D-m orthogonal coordinates,
using a rotation extending P, gives EXACTLY

    P Z_D has density c_(m,b)<z>^-b.                 (PCM1)

Indeed, the integral of (1+|z|^2+|u|^2)^(-B/2) over u in R^(D-m)
equals a constant times (1+|z|^2)^[-(B-D+m)/2], and its total mass
is one. The exponent is b, not B, and the observed tail margin is b-m.

For any joint law with E|V|^2 finite, set

    Y_full=X+epsilon Z_D,     Y=P Y_full.

Suppose Cov(V|Y_full=y_full)>=kappa Id_D at every full output.
The total conditional covariance identity gives

    Cov(V|Y)
      =E[Cov(V|Y_full)|Y]
         +Cov(E[V|Y_full]|Y)
      >=kappa Id_D.                                 (PCM2)

This is a change of observation of one joint law. It never identifies
PV with a separate m-dimensional physical process. With positive
Student densities, the identity can be written as an integral over
the hidden full-output coordinates and holds at every y, not merely
after selecting unrelated almost-everywhere versions. The finite
second moment and bounded positive kernels justify those integrals.

## 2. Application to the actual ambient natural law

Keep the full D-dimensional ordinary natural law of PPC27, with all
receiving marks, canonical drift, and true reset intact. Use MAL26 v2
with the full Student exponent B just defined. Its actual full-output
covariance lower bound has scale

    Phi_sigma(epsilon)=epsilon                    for sigma<1,
                       epsilon log(1/epsilon)      for sigma=1,
                       epsilon^(2/(1+sigma))       for sigma>1.

At positive elapsed time, PCM1--2 give the stronger conclusion

    Cov(V_t | PX_t+epsilon Z_m=y)
                       >=c Phi_sigma(epsilon) Id_D. (PCM3)

This holds separately under each nonzero ORIGINAL immutable color,
by applying MAL to its normalized actual law. Constants depend on
the fixed D,m,b,sigma, ellipticity and elapsed-time buffer, but not
on the output or color mass. The full-profile exponent B is used
only in MAL. There is no requirement B+p<D+2sigma.

PPC1 follows by multiplying PCM3 by P and P^T. The existing detailed
receiving-tail/annular proof of PPC1 remains valid; PCM3 is an additional
stronger statement with a shorter proof, not a correction of that proof.

## 3. Conditional moments keep the observed tail threshold

Assume the genuine birth has V_0 distributed as eta_D independently
of (I,X_0), and PX_0 lies in a fixed compact set. For a fixed p_*>=3,

    b+p_*<D+2sigma.                                 (PCM4)

NML's full path moment and the same Student numerator/compact-mass
denominator comparison as PPC27 yield, separately for each color,

    sup_y E_i[<V_t>^p_* |Y=y]<=C epsilon^-b.          (PCM5)

The numerator involves <PX_t>^b<V_t>^p_*, bounded by the full
path moment of order b+p_*. Only projected initial position needs
to be compact. In particular,

    L_epsilon:=sup_(i,y) E_i[<V_t>^3|Y=y]
                                      <=C epsilon^(-3b/p_*).

The full velocity, rather than just PV, is allowed in these inequalities.
The observed dimension condition b>m and ambient path-moment
condition b+p_*<D+2sigma remain separate. All dimensions and
moment orders are fixed before a vanishing-defect sequence is chosen.

## 4. Full-feature affine regression and physical current

At each partial output let

    p=E_y I, mu=E_y V, A=V-mu, Sigma=E_y[A tensor A],
    b_V=Sigma^-1 E_y[(I-p)A],
    F=p+b_V dot A, e=I-F, R_y=E_y e^2.

The feature is all of V. For clarity b_V denotes the regression
coefficient; b without a subscript remains the Student exponent.

With the exact projected transport PX'=PV, the reverse transport
current is

    T=2 int m(y) H(y):grad_y b_V(y)dy,
    H=E_y[e (P A) tensor A].                        (PCM6)

For the contraction, H has m position rows and D velocity columns.
The collision work is the full

    J=E[b_V(Y)^T Gamma_Q(V) b_V(Y)].

Let r=p(1-p), Delta=mu_1-mu_0,
W=(1-p)Sigma_0+pSigma_1, and
tau=(1+r Delta^T W^-1 Delta)^-1. The same binary identities as PPC give

    R_y=r tau,
    e=tau(I-p)-b_V dot (V-mu_I),
    R_y=r tau^2+b_V^T W b_V.

PCM3 gives W>=kappa Id_D with kappa=c Phi_sigma(epsilon).
The full conditional third moments yield

    |E_y[e A tensor A]|
       <=C[R_y L_epsilon^(2/3)
                          +sqrt(R_y/kappa)L_epsilon].

Since P is a contraction, this also bounds H. Differentiation of the
partial observation kernel and affine orthogonality give

    sum_(j=1)^m (partial_j b_V)^T Sigma(partial_j b_V)
                                  <=C epsilon^-2 R_y.

Pair in the SAME covariance metric and integrate, exactly as in PPC:

    2 int m |H:grad_y b_V|
          <=C epsilon^(-1-3b/p_*) Phi_sigma(epsilon)^-1 R. (PCM7)

The full directional sector estimate gives, for immutable I,

    -R' <=[2C_L+C epsilon^(-1-3b/p_*)/Phi_sigma]R-J/2. (PCM8)

The width is fixed in this formula. A varying observation adds its
actual scale derivative. An external source adds its full current
optimizer/incoming-parent refit. No hidden coordinate is discarded
from the physical law, its receiving tails, or the collision work.

One can verify PCM6 directly before centering: spatial transport
differentiates only y and contributes PV. Terms with a constant
feature or an affine normal equation vanish. The remaining tensor
is E_y[e (PV-Pmu) tensor (V-mu)]. This establishes the mixed
dimension formula without a claimed Markov law for the projection.

## 5. Estimator comparisons and interfaces

Using full V can only DECREASE the risk relative to a predictor using
only PV, at this same partial observation. Coarsening full position
observation to PX can only INCREASE the risk when the feature remains
full V. These are nested estimator classes; neither comparison
changes the actual prior.

At genuine product birth, V is independent of (I,X_0,Y), so the
full-feature optimizer has b_V=0 and the risk is exactly the
partial-position Brier risk. Any decoder depending only on PX remains
an admissible constant-in-V predictor at later times and bounds the
full-feature risk from above. A native decoder known only as a function
of all X cannot be substituted by such a decoder without proof.

Consequently the open target-facing interface is unchanged: after a
fixed-dimensional lift and full natural rebuild, the exact native
birth/time weights, same decoder, and coarse/fine faces must be checked
for partial observation. PCM3--8 solve the covariance and affine
calculus portions of that interface, not the native chronology.

The positive-noise clock still diverges. This note makes no zero-noise
propagation, weak-Harnack, or target-closure claim.

## Frozen dependencies and provenance

- MAL26 v2, 339fb2fb8f461747a991a78c011f0af2b1660066:
  full-output all-color annular covariance lower bound.
- NML v2, 4e3c82f3e99140dcb5623cce6f500514d923e758:
  actual product-born full path moments and fixed-dimensional lift.
- PPC27 v1, ceb96e2862ca84afb144935e06228a8e17aaa501:
  complete partial-observation moment, binary and physical ledger proof.
- ZAF26 v2, d2c5c15fb8a85feff665ae64adb598835bb55ad9,
  and ARS26 v2, 1d6a1b228045c2575974a15936762c43e79e1c7d:
  full affine normal equations and fixed-parameter legality.

The exact Student marginal and conditional variance are elementary
general facts. Their application here was suggested by alternative_route.
The explicit full-feature partial-observation ledger is derived above.
