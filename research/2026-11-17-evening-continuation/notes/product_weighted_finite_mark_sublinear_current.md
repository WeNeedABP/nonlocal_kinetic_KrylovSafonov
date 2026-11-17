# A full-mark weighted sublinear defect and its sharp symmetric exponent

Date: 2026-11-17 UTC. Author: `/root/product_current`.
Identifier: **WFD28**, version 1.
Status: exact auxiliary theorem; independent audit requested.
The unrestricted target and the common-flow alignment remain unresolved.

The mechanism of sublinear overlap is inherited from SLP/FJL (9 November),
not newly discovered here. This note sharpens FJL's sufficient exponent
for the symmetric monomial and pays its entire previously unpriced
spatial-weight correction. The payment uses a LOWER log-Hessian bound
for the fixed weight, and retains every stable receiving mark. It has
no copy-age singularity. The exact quantity controlled is the COMBINED
aligned defect; separate physical and auxiliary terms can still be
infinite at an atomic Gaussian prior.

## 1. Pointwise weighted gradient-Bregman inequality

Fix `0<lambda<=Lambda` and

    0<p<1,  p<=p_*:=2lambda/(lambda+Lambda),  r=p/2.

Let `R(P)=(P_0 P_1)^r`, with both P_i positive, and let
`N_i=q_i P_i`, `lambda<=q_i<=Lambda`. Put

    c=r(q_0+q_1),  x_i=P_i'/P_i>0,
    R(x)=(x_0 x_1)^r,  rho>0,
    B_(q,rho)(x)=rho R(x) sum_i r q_i/x_i
          +sum_i r(q_i-c)x_i-(2-p)c.                 (WFD1)

Then, with `gamma=1/(2-p)`,

    B_(q,rho)(x)>=(2-p)c(rho^gamma-1)                (WFD2)

for every positive receiving pair and every rho. This is a source-row
statement; q_i is not evaluated at the receiver.

### Proof by an exact minimization

Write

    x_0=exp(u+v), x_1=exp(u-v),
    D=(q_0+q_1)/2, theta=(q_0-q_1)/(q_0+q_1),
    A(v)=cosh(v)-theta sinh(v),
    B(v)=cosh(v)+theta/(1-p) sinh(v).

Since `|theta|<1` and
`|theta|<=kappa:=(Lambda-lambda)/(Lambda+lambda)<=1-p`, both A and B
are positive. Direct substitution gives

    B_(q,rho)/c
       =rho A(v) exp(-(1-p)u)+(1-p)B(v)exp(u)-(2-p).

Weighted arithmetic-geometric mean, or minimization in u, gives

    rho A exp(-(1-p)u)+(1-p)B exp(u)
         >=(2-p)[rho A B^(1-p)]^(1/(2-p)).          (WFD3)

For `|a|<=1`, the function `log(cosh(v)+a sinh(v))` is convex, since
its second derivative is `(1-a^2)/(cosh(v)+a sinh(v))^2`. Therefore

    F(v)=log A(v)+(1-p)log B(v)

is convex, with `F(0)=F'(0)=0`. Hence `A(v)B(v)^(1-p)>=1`.
Substitute this in WFD3 to prove WFD2. Endpoint values `|a|=1` are
legal: that logarithm is linear and the denominator stays positive.

### Scope of sharpness

For rho=1, p_* is SHARP for nonnegativity of this pointwise source
remainder uniformly over q and x, within `0<p<1`. If `p>p_*`, take
`q_0=Lambda,q_1=lambda`, so `theta>1-p`. For sufficiently negative v,
`(1-p)cosh(v)+theta sinh(v)<0`. Let u increase to infinity. Its term
with exp(u) then tends to minus infinity, while the first term with
exp(-(1-p)u) tends to zero. Thus WFD2 with rho=1 fails.
This is not a sharpness assertion for a PAIR-SUM current, the target
PDE, or every other coefficient potential.

## 2. Exact fixed-weight finite-mark ledger

Let

    J_e phi(y)=[phi(y+e)+phi(y-e)-2phi(y)]/2.

At one fixed observation, assume P_i,N_i are positive smooth densities
with `lambda P_i<=N_i<=Lambda P_i`. A Gaussian convolution of any
finite colored priors with a bounded same-prior label is an example
on every fixed positive covariance floor. Let w>0 be a fixed output
weight. Define

    E_w=int w R(P),
    L_w=int w sum_i N_i R_i(P)=int w R(P)c,
    J_phys,w=int w sum_i R_i(P) J_e N_i.             (WFD4)

Auxiliary eta applies the SAME J_e to all four arrays P_i,N_i, and
holds their latent label fixed. For integrable terms, self-adjointness
of J_e and the product rule give exactly

    2J_phys,w-partial_eta L_w
       =(1/2)int sum_(eps=+,-) w(y) R(P(y))
          B_(q(y),rho_eps(y))(x_eps(y)),             (WFD5)

where `rho_eps=w(y+eps e)/w(y)` and
`x_(eps,i)=P_i(y+eps e)/P_i(y)`.

To verify every weight term, the source coefficient of N_i(y) in
`2J_phys,w-partial_eta L_w` is
`w(y+eps e)R_i(P(y+eps e))-w(y)R_i(P(y))
-w(y)sum_k R_ik(P(y))(P_k(y+eps e)-P_k(y))`, summed over eps with
factor 1/2. Dividing by `w(y)R(P(y))` gives WFD1. This is precisely
FJL15's weight term combined with its source Bregman remainder.

Applying WFD2 yields the full signed bound

    2J_phys,w-partial_eta L_w
       >=(2-p)int R(P)c w^(1-gamma) J_e(w^gamma).    (WFD6)

No absolute translation ratio of w is taken. This is why arbitrary
large stable receiver locations do not create a new tail-moment premise.

## 3. Lower log-Hessian weights give a finite full-stable clock

Assume

    Hess(log w)>=-A Id,  A>=0.                      (WFD7)

For every y,e, Taylor's lower bound gives

    [w(y+e)^gamma+w(y-e)^gamma]/[2w(y)^gamma]
       >=exp(-gamma A|e|^2/2)
                         cosh(gamma grad(log w)(y).e)
       >=exp(-gamma A|e|^2/2).

Consequently

    J_e(w^gamma)/w^gamma
       >=-min(gamma A|e|^2/2,1).                   (WFD8)

Using `0<c<=pLambda` in WFD6 gives

    2J_phys,w-partial_eta L_w
       >=-p(2-p)Lambda min(gamma A|e|^2/2,1) E_w.  (WFD9)

The bound depends only on the LOWER Hessian constant. No upper bound
on a weight translation ratio or derivative of the physical row occurs.

Now take the actual free kinetic mark `e=L_s z`, with original even
row q_s(z) against `nu(dz)=|z|^(-d-sigma)dz`, `0<sigma<2`.
At each mark use its OWN same-prior label
`N_(i,z)=(q_s(.,z)mu_s^i)*g_(2C)`. The posterior ratio stays in
[lambda,Lambda]. On a bounded physical-time strip, `||L_s||` is bounded.
The negative part in WFD9 is integrable over the ENTIRE stable measure:

    int min(gamma A |L_s z|^2/2,1) nu(dz)
       <=C_(d,sigma)(gamma A/2)^(sigma/2)||L_s||^sigma <infinity.
                                                               (WFD10)

For A=0 the right side is zero by direct interpretation. Thus the
full combined defect has a lower bound `-C E_w`, with structural C
for the declared fixed weight and time strip. It has no factor
`(T-s)^(-1)` or inverse observation width. This pays the weighted
aligned defect; it does not assert a single common auxiliary flow.

## 4. Integrability and full-tail limiting order

First take a fixed positive Gaussian floor and a bounded mark annulus.
All colored masses and labels stay the same as those of the actual law.
If one original color has zero total mass, every affinity is zero and
that trivial case is removed. Gaussian posterior shift formulas and
Holder with the three exponents r,r,1-p justify finite-annulus pairings
for the weights of Section 5. For example the factor
`P_i(y+e)/P_i(y)` is a posterior exponential of the ORIGINAL Gaussian
noise; all its fixed-shift moments exist. Positive-floor derivatives
likewise use Gaussian polynomial moments. This gives the exact WFD5
without a latent moment assumption.

For the full stable measure, define the combined defect by the source
Bregman integrand in WFD5. Its negative part is dominated by the
integrable function in WFD9--10. Expanding annuli therefore defines an
extended integral bounded below by `-C E_w`, by applying monotone
convergence to the positive part after adding that majorant. It can be
plus infinity. The comparison is not obtained by separately subtracting
two infinite currents.

In fact separate physical and auxiliary terms MAY be infinite at an
atomic Gaussian prior: a far receiver is paired with a sublinear
entropy derivative growing exponentially where the old color density
is small. WFD10 controls the negative part of the COMBINED defect,
not the absolute value of either current. If the actual application
establishes separate convergence, WFD5 passes to it; otherwise retain
the finite-annulus identities and this one-sided combined interpretation.
The fixed structural p precedes every annulus and native limit.

## 5. The inherited global fine face and the new product budget

Take any fixed smooth positive probability density varpi on R^n and
put `w=varpi^(1-p)`. An example is normalized
`varpi(y)=C_m(1+|y|^2)^(-m)`, `m>n/2`; its log-Hessian has a fixed
lower bound. In global free kinetic coordinates this weight is fixed.
In physical coordinates its pullback is transported by the free
kinetic flow; the common transport contribution cancels that weight's
actual time derivative. No mixed observation/transport commutator is
thereby discarded.

SLP14's exact Holder argument gives, for mass at most one,

    E_w<=B^(p/2),
    B=int P_0P_1/(P_0+P_1).                         (WFD11)

Indeed `R=P^p[u(1-u)]^(p/2)`; generalized Holder uses exponents
p/2,p/2,1-p and `int varpi=1`. Thus L_w<=pLambda E_w has a genuine
native color fine face, unlike the normalized bilinear collision U.
This fine-face argument is inherited from SLP, with no new phase
volume or inverse-density premise.

Apply TCH27's construction to k independent ACTUAL copies restricted
only to equality of their INITIAL original bits, without normalization.
Keep the covariances C_j and their auxiliary mark parameters separate,
and retain original masses pi_i^k and original birth weights. With
product output weight and independent coordinates,

    F=product_j E_(w,j),
    mathcal L_j=L_(w,j) product_(ell!=j) E_(w,ell).

The current and each block auxiliary derivative factor exactly, just
as in TCH7--10. If all C_j<=C_max for the SAME one-copy original prior,
data processing for the ordinary Brier risk gives B_j<=B_max, hence

    F<=B_max^(kp/2)<=B_max  whenever kp/2>=1.        (WFD12)

This is pointwise at the exact prior. It therefore remains valid under
original outer source-fiber or physical-time integration, without a
power-of-an-average step. A finite structural copy count restores the
linear native B width budget for this inherited sublinear affinity.
The k weight-error contributions from WFD9 are bounded by Ck F and
therefore by Ck B_max. The copy count and coarse product masses are
retained; this is not a new enlarged isotropic target equation.

## 6. Additional sign reserves and retained limitations

For unweighted aligned marks and STRICT p<p_*, put

    c0=[2lambda-p(lambda+Lambda)]/[4(1-p)]>0.

Apply WFD2 at rho=1 to the shifted labels q_i-c0. Their ellipticity
interval still satisfies the required symmetric exponent condition.
For a constant label c0, the physical action is c0 times common heat
and its linear potential is pc0 E. Therefore the integrated identity
also retains

    2J_phys-partial_eta L >=(2-p)c0 partial_eta E >=0. (WFD13)

This is an INTEGRATED reserve; no identical pointwise comparison with
an unweighted concavity remainder is asserted. A weighted use must keep
its exact additional weight terms; WFD9 alone is sufficient for the
full-tail payment established here.

For local matrices, the independently reconstructed PBC3 identity at
0<p<1 shows a further sharp quadratic fact. With
`kappa=(Lambda-lambda)/(Lambda+lambda)`,
`||D^(-1/2)Delta D^(-1/2)||<=2kappa`. Thus its residual is nonpositive
when `p<=1-kappa^2=4lambda Lambda/(lambda+Lambda)^2`, and strictly
coercive in both full and difference scores below that threshold.
This sharp symmetric local threshold improves SLP's sufficient constant;
the matrix-divergence mechanism and weighted localization remain inherited.

The central open obligation has NOT changed: for arbitrary q_s(z),
there is a different label N_(i,z) for every mark. The sum of their
ALIGNED derivatives is not proved to be a derivative of one bounded
common potential. Summing their bounded values against the infinite
stable mark mass diverges. A Gaussian or correlated kinetic copy also
introduces extra directions, covariance faces, and changing labels.
WFD9--12 pay the fixed weight and linear width budget; they do not
remove these alignment and covariance-domain obligations, true exit
terms, live-label source terms, or posterior-refit denominators.

## Provenance and verification

Inherited SLP v2: `research/2026-11-09-signed-current/notes/sublinear_overlap_linear_tensor_potential.md`,
blob `a5d0e9798b7d8e8057903733d72a059622422968`, with audit
`5e377b1f5b5673b3adb3a3754caa2dd9aafa11c8`.
Inherited FJL: `finite_jump_sublinear_overlap_linear_label_identity.md`,
blob `7b4cfd3d0219ede91650e08e6b8a9e1a28367142`, with audit
`768360d946d4eb3f9c3d216acfff5e7df9b1f57a`.
TCH27 v2: `23c4a61bf3d7e1a924e3880cc9b2c9ed1e13631a`.
PBC28 v1 (same window) records the symmetric local p-family and the
bilinear/normalization scope. The new content here is WFD2's sharp
symmetric pointwise threshold, WFD6--10's full-stable fixed-weight
payment, and WFD12's combination with the independently parameterized
original-color product construction.

Independent written review is requested at the frozen source bytes.
No full target candidate or novelty claim is being made.

Fixed new window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
