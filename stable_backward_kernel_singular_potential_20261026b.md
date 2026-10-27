# A stable kinetic singular potential from the backward heat kernel

Date: 2026-10-27. Author: `/root/clock_hessian/general_prior_passive`.
Status: proved additive-kernel lemma; independent audit requested. This is not a theorem for arbitrary joint couplings and is not a counterexample to the repository's Holder target.

Provenance: `/root/clock_hessian` requested an independent stable replacement for the Brownian potential, after a probe proposed by `/root/entropy_flux`. The parent supplied the Hou--Zhang heat-kernel reference. The weighted backward-kernel construction below is the author's alternative to convolving a preassigned homogeneous source. It chooses a new source comparable to the requested source, rather than proving regularity for every comparable source.

## SBP1. Statement and normalization

Let `0<sigma<2`, `m=1+sigma`, and let `L_t` be the scalar symmetric stable process whose characteristic function is `exp(-t|xi|^sigma)`. Its velocity generator is denoted `D_sigma`; its Levy density is `c_sigma |w|^(-1-sigma)` for the corresponding positive normalization constant. Put

    L0 = W partial_Y + D_sigma,
    Z_t(Y,W) = (Y+tW+integral_0^t L_s ds, W+L_t),
    rho(Y,W) = |Y|^(1/m)+|W|,
    delta_l(Y,W) = (l^m Y,l W),
    Q = m+1 = sigma+2.

Write `p_t(z,z')` for the transition density, and set

    K_t(z) = p_t(z,0).

For every

    0 < p < min(1,sigma),   a=(2-p)/sigma>0,                 (SBP1)

define nonnegative extended functions

    P(z)   = integral_0^infinity t^a K_t(z) dt,
    phi(z) = a integral_0^infinity t^(a-1) K_t(z) dt.         (SBP2)

Then, with constants depending only on `sigma,p`, all of the following hold:

1. `P` and `phi` are finite, positive and continuous off the origin, infinite at the origin, and

       c rho^(-p) <= P <= C rho^(-p),
       c rho^(-p-sigma) <= phi <= C rho^(-p-sigma).           (SBP3)

2. `P` is `C^1` in `Y` and `C^2` in `W`, with these derivatives continuous jointly at every off-origin point, including `(0,W)` for `W!=0`. More precisely,

       |partial_W^j P(Y,W)| <= C rho(Y,W)^(-p-j), j=0,1,2,
       |partial_Y P(Y,W)|   <= C rho(Y,W)^(-p-m).            (SBP4)

   Thus at fixed `Y`, with `delta=|Y|^(1/m)`, the requested slice bounds are `C(delta+|W|)^(-p-j)`.

3. If `P_s` denotes the additive kinetic semigroup, then

       P = integral_0^infinity P_s phi ds,                  (SBP5)
       L0 P = -phi                                         (SBP6)

   pointwise at every off-origin point. The nonlocal velocity action in (SBP6) is an ordinary convergent compensated integral, including when `Y=0,W!=0`.

The range in (SBP1) is sufficient for this construction, not asserted sharp. In particular it is nonempty for every stable order, including `sigma<=1`.

## SBP2. The only external heat-kernel input

The primary source is Hou and Zhang, *Heat kernel estimates for nonlocal kinetic operators*, arXiv:2410.18614v1, Theorem 1.1, https://arxiv.org/html/2410.18614v1 . We use its time-one upper derivative estimate and positivity only. For `k,l` among the finitely many derivatives needed below, that estimate implies

    |partial_x^k partial_v^l p_1(0,(x,v))|
        <= C_(k,l) (1+|(x,v)|)^(-Q).                        (SBP7)

Indeed its extra factor `(1+dist(x,[0,v]))^(-sigma)` is at most one. Its positive lower bound also implies strict positivity of the time-one density. No time exponent is copied from the displayed theorem: the general-time formulas below follow directly from exact stable scaling. This avoids the apparent time-scaling typographical issue in the displayed HTML version.

For clarity put `k_t(x,v)=p_t(0,(x,v))`. Exact scaling and the deterministic source shear give

    k_t(x,v) = t^(-Q/sigma) k_1(t^(-m/sigma)x,t^(-1/sigma)v),
    K_t(Y,W) = k_t(-Y-tW,-W).                               (SBP8)

Under a source `W` derivative, the two normalized arguments in the second formula change by `-t^(-1/sigma)` each. Under a source `Y` derivative only the first changes, by `-t^(-m/sigma)`. Consequently (SBP7) gives

    |partial_W^j K_t(z)|
       <= C_j t^(-(Q+j)/sigma) (1+|z_t^*|)^(-Q), j=0,1,2,
    |partial_Y K_t(z)|
       <= C t^(-(Q+m)/sigma) (1+|z_t^*|)^(-Q),              (SBP9)
    z_t^* = (-t^(-m/sigma)(Y+tW),-t^(-1/sigma)W).

The mixed target derivatives entering `(partial_x+partial_v)^j` are explicitly covered by (SBP7). We do not replace a source velocity derivative by a target velocity derivative alone.

## SBP3. Small-time estimates on the whole kinetic sphere

Consider the compact sphere `rho(z)=1`. There are `t_0,c>0`, depending only on `sigma`, for which

    |z_t^*| >= c t^(-1/sigma),   0<t<=t_0, rho(z)=1.        (SBP10)

If `|W|>=1/2`, use its second coordinate. Otherwise `|Y|>=2^(-m)` and, for a sufficiently small fixed `t_0`, `|Y+tW|>=2^(-m-1)`; its first coordinate is then even larger than the right side. This proves (SBP10) uniformly, including the velocity axis and the one-jump boundary rays.

Combining (SBP9) and (SBP10),

    K_t(z) <= C,
    |partial_W^j K_t(z)| <= C t^(-j/sigma), j=1,2,
    |partial_Y K_t(z)| <= C t^(-m/sigma),                   (SBP11)

uniformly on the sphere for `0<t<=t_0`. These estimates do NOT claim a Gaussian off-diagonal decay. The bounded `K_t` at the velocity axis is enough after choosing the time weight in (SBP2).

For `t>=1`, the normalized source arguments stay bounded on the sphere. Dropping the final factor in (SBP9) gives

    K_t <= C t^(-Q/sigma),
    |partial_W^j K_t| <= C t^(-(Q+j)/sigma),
    |partial_Y K_t| <= C t^(-(Q+m)/sigma).                  (SBP12)

Intermediate times are harmless by the same estimates. Identical uniform estimates hold on every compact set disjoint from zero, either by the preceding two-case argument or by stable dilation with dilation parameters in a compact interval.

## SBP4. Convergence, regularity, homogeneity and comparability

At small time the integrands defining `P`, `phi`, `P_WW`, and `P_Y` are bounded respectively by constants times

    t^((2-p)/sigma),
    t^((2-p)/sigma-1),
    t^(-p/sigma),
    t^((1-p-sigma)/sigma).                                 (SBP13)

All are integrable at zero under (SBP1). The first velocity derivative is easier. The two restrictive inequalities are exactly `p<sigma` for the second velocity derivative and `p<1` for the source spatial derivative.

At large time their bounds are respectively

    t^(-1-p/sigma),
    t^(-2-p/sigma),
    t^(-1-(p+2)/sigma),
    t^(-1-(p+m)/sigma),                                    (SBP14)

which are integrable since `p>0`. Dominated differentiation proves the stated continuous derivatives of `P`; dominated convergence proves continuity of `phi`. In particular no unproved angular regularity is assumed at `Y=0,W!=0`.

The dilation identity from (SBP8) is

    K_(l^sigma t)(delta_l z) = l^(-Q) K_t(z).

Changing variables in (SBP2) therefore yields

    P(delta_l z)=l^(-p)P(z),
    phi(delta_l z)=l^(-p-sigma)phi(z).                       (SBP15)

On `rho=1` both functions are continuous and strictly positive. Strict positivity follows already by integrating over `1<=t<=2`, where the source arguments vary in a compact set and the positive time-one kernel has a positive minimum. Their maxima on the sphere are finite by (SBP13)--(SBP14). Compactness plus (SBP15) proves (SBP3). The differentiated dilation identities and bounded derivatives on the sphere prove (SBP4).

At `z=0`, `K_t(0)=t^(-Q/sigma)k_1(0)>0`. Thus the small-time integrals in (SBP2) diverge, as asserted.

## SBP5. Potential identity without exchanging a signed integral

Chapman--Kolmogorov gives, for every `s,t>0`,

    P_s K_t(z) = integral p_s(z,z')p_t(z',0) dz'
                = K_(s+t)(z).

Every integrand here and in (SBP2) is nonnegative. Tonelli and the substitution `u=s+t` therefore give

    integral_0^infinity P_s phi(z) ds
      = a integral_(s,t>0) t^(a-1) K_(s+t)(z) dt ds
      = integral_0^infinity K_u(z)
             [a integral_0^u t^(a-1)dt] du
      = integral_0^infinity u^a K_u(z)du = P(z).             (SBP16)

This proves exactly the requested semigroup-potential representation for the source selected in (SBP2). It is not merely a formal solution of a homogeneous angular equation.

## SBP6. The full nonlocal generator identity

First check that the additive jump action on `P` exists off the origin. At a fixed off-origin source, Taylor's formula and the local bound for `P_WW` control the compensated integrand for small `w` by `Cw^2`. At infinity `P(Y,W+w)<=C|w|^(-p)`, so the uncompensated tail is integrable against `|w|^(-1-sigma)`. On bounded receiving sets the only possible additional singularity is `Y=0,W+w=0`. There (SBP3) bounds the receiving value by `C|W+w|^(-p)`; since the source has `W!=0`, the Levy density is locally bounded at that mark. Its integral is finite because `p<1`.

For `0<epsilon<R`, define

    P_(epsilon,R)(z)=integral_epsilon^R t^a K_t(z)dt.

The backward transition equation gives `L0 K_t=partial_t K_t`. For this finite time interval the kernels and their needed derivatives are bounded smooth functions, and the Levy integral can be interchanged with the time integral by small-jump Taylor estimates and finite large-jump rate. Integration by parts gives

    L0 P_(epsilon,R)
      = R^a K_R-epsilon^a K_epsilon
          -a integral_epsilon^R t^(a-1)K_tdt.               (SBP17)

The boundary terms tend to zero: at small time use boundedness from (SBP11) and `a>0`; at large time use `R^aK_R=O(R^(-1-p/sigma))`.

To pass the left side to `L0P`, the transport derivatives converge by (SBP13)--(SBP14). On a sufficiently small interval of marks around zero the absolute second derivatives of every truncated potential are bounded by the same finite integral of `t^a|partial_WW K_t|`, uniformly on a compact neighborhood of the source. Taylor therefore gives a common `Cw^2` majorant. On the remaining marks, `0<=P_(epsilon,R)<=P`, and the just-verified receiving integrability dominates the values; their source values and derivatives are bounded as well. Dominated convergence proves convergence of the full compensated jump action. Sending `epsilon` to zero and `R` to infinity in (SBP17) establishes (SBP6), including the velocity axis.

## SBP7. Exact scope and the remaining coupling obligation

This construction establishes the requested additive potential with a comparable, explicitly defined source for every fixed `0<sigma<2`. It does not prove the same regularity for a preassigned explicit norm power; that stronger statement is unnecessary if only a positive source comparable to `rho^(-p-sigma)` is needed.

The receiving integrability in SBP6 uses the ABSOLUTELY CONTINUOUS additive difference Levy measure. It does not control an arbitrary coupling of two stable marginals. At `Y=0,W!=0`, a legal joint coupling can put positive difference-mark mass at `-W`, producing an infinite receiving value of `P`. Consequently (SBP6) and the slice derivative bounds alone do not establish a stable high-contrast polarity theorem, a perturbation estimate uniform over arbitrary joint plans, or a no-go theorem for global stable coupling costs. Any such extension must separately control the receiving singularity and justify its chosen stopped process or generator inequality.

