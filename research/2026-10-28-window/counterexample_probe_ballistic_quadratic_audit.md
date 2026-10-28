# Independent audit of ballistic conditional quadratic retention

Date: 2026-10-28. Auditor: /root/counterexample_probe.
Disposition: **NO_GAP_FOUND** in the bounded-jump actual-law statement.

## BQA1. Frozen source and exact scope

Audited all of `reset_trace_ballistic_weight_quadratic_production.md`,
BQP1--6, frozen blob `b2d447a5288200e28828e7810183b273434e0d3b`.
Also read `natural_scale_weighted_covariance_coercivity.md`, NVC1--7,
blob `b64896b6faf6a2e5044ddf9d4c87f6c232829aae`, to check the actual-law
interface and comparison with its natural-scale conditional estimate.
The BQP proof itself was reconstructed from its generator identities,
without importing a comparison theorem for the convolved current.

The law is existing and conservative, with X'=V, zero symmetric-truncation
drift, no continuous velocity martingale, and even predictable density
between the stable bounds ON |w|<=R and zero outside that fixed ball.
Predictable dependence on the full past and on an initial tag is allowed.
The finite upper jump cutoff is load-bearing for the relative-weight
estimates. NVC7 explains the authorized reduction from an original
full-stable exact-label failure law by suppressing its large jumps; BQP
does not assert these uniform relative bounds for unrestricted large marks.

## BQA2. Pointwise weight costs

Write kappa=h/r and

    g_h(x,v)=W(v)phi_r(y-x-hv),
    R_h(w)=g_h(x,v+w)/g_h(x,v).

On bounded |w|<=R the algebraic W ratio is uniformly bounded above and
below, independently of v. The bracket inequality
<z+w>/<z><=C(1+|w|) and its reverse therefore give

    R_h(w)+R_h(w)^(-1)<=C_R(1+kappa|w|)^p.

The logarithmic first derivative in v is O(1+kappa), and the ordinary
second derivative divided by g is O((1+kappa)^2). On a centered mark
ball of radius comparable to min(R,(1+kappa)^(-1)), all intermediate
weight ratios are uniformly bounded. Taylor's formula there controls
the centered generator integrand and (R_h-1)^2/R_h by
C(1+kappa)^2|w|^2. Their integral costs O((1+kappa)^sigma).

Outside that ball the radial stable integral is controlled by

    integral_(1/kappa)^R (1+kappa u)^p u^(-1-sigma)du,

with the empty/small-kappa cases handled by the uniform bounded-ratio
estimate. For 1<p<sigma this costs O(kappa^sigma); for p>sigma it costs
O_R(kappa^p). This proves the respective bounds for |ell_h|+H_h used
in BQP2 and BQP6. The finite R is exactly why the second regime needs
no extra restriction such as p>2-sigma. In all dimensions the angular
integration leaves the same radial power u^(-1-sigma).

On the same small ball, the stable lower density and the positive
ratio lower bound give

    integral w tensor w R_h(w)K(w)dw
       >=c(1+kappa)^(sigma-2)I_d.

The constants may depend on the fixed R, weights, and structural
ellipticity bounds, as stated. They do not depend on the actual state,
observation center, past, r, or h.

## BQA3. Product identity and directional drift payment

For q(v)=xi+zeta.dot v, let

    ell=L_K g/g,
    beta=integral w(R_h-1)K(w)dw,
    A=integral w tensor w R_h K(w)dw,
    H=integral (R_h-1)^2/R_h K(w)dw.

The beta integral is absolutely convergent near zero because its
integrand is O(|w|^2). Evenness removes the finite-annulus linear
terms when the compensation cutoff is changed. Direct expansion of
the compensated product therefore gives, exactly,

    L_K(g q^2)/g=q^2 ell+2q zeta.dot beta+zeta^T A zeta.

No coefficient derivative is taken. Cauchy--Schwarz gives

    (zeta.dot beta)^2<=(zeta^T A zeta)H,

and hence the last two terms are at least
(1/2)zeta^T A zeta-2Hq^2. The preceding pointwise estimates yield

    L_K(g q^2)>=c B(h)g|zeta|^2-C A_cost(h)g q^2.

This verifies the scalar and vector calculations, including the SAME
deterministic rate that controls the mass error and the retained
parent quadratic. It avoids a determinant estimate and loses no
dimension-dependent power.

## BQA4. Conditional integration retains the parent matrix

With h=t-u,

    (partial_u+v.dot grad_x)g_(t-u)=0,

and the same cancellation holds after multiplication by q(v)^2.
For each fixed r, time window, and affine q, both test functions are
bounded since W(v)(1+|v|^2) is bounded. Their velocity generators have
deterministic finite bounds: the product formula above and the bounded
mark ratio control every term, including absolute values. Localizing
first cancels transport before expectations; removing localization
therefore requires no initial first velocity moment. The bounded test
and bounded finite-time drift give a true conditional martingale
identity, rather than merely a local one.

The conditional means m and f then satisfy

    -C A_cost(t-u)m<=m'<=C A_cost(t-u)m,
    f'>=c B(t-u)m-C A_cost(t-u)f.

Using the same larger C in both inequalities, the integrating factor
exp(C integral_s^u A_cost(t-v)dv) gives the mass lower bound and makes
the source at least c B(t-u) times the ORIGINAL ballistic parent
weight. Integration yields the parent-square coefficient exp(-C F)
and production c exp(-C F)Psi exactly as stated. The mass upper bound
has exp(+C F).

Intersecting null sets over rational (xi,zeta) and then using continuity
of the conditional quadratic forms justifies the simultaneous Loewner
inequality and choices measurable in the known past. No single event
depending on all affine directions is being assumed.

## BQA5. Scales, covariance, and posterior normalization

For the one-dimensional 1<p<sigma regime, substituting
delta=epsilon^sigma and r=epsilon^(sigma+1) gives

    F=epsilon^sigma+1/(sigma+1),
    Psi comparable to epsilon^2.

Thus BQP recovers the natural-scale conditional production by a separate
analytic argument. At delta<=r, the cost is instead Cdelta with
production cdelta, retaining a coefficient tending to one.

For any d and p>max(d,sigma), the cost and source are

    F_p=delta+delta^(p+1)/[(p+1)r^p],
    Psi=int_0^delta(1+h/r)^(sigma-2)dh.

At delta=r^[p/(p+1)], F_p is bounded and direct integration gives
Psi comparable to r below order one, r log(1/r) at order one, and
r^[1-(sigma-1)/(p+1)] above order one. All exponents and the logarithmic
case in BQP6 check.

Averaging the matrix estimate and centering at the actual observed
weighted mean drops only a nonnegative parent square. The mass upper
bound then gives covariance >=c exp(-2C F_p)Psi I_d. This is the same
observation weight on both sides; there is no velocity-weight mismatch.

With bounded initial phase and bounded jumps, exponential velocity
tests give a uniform finite-horizon exponential moment. Compact
containment of (X,V) supplies observation mass >=c r^(p-d) on compact
y regions. The posterior second-moment tail numerator is at most
C r^(-d)exp(-cL), so division costs r^(-p). Choosing
L=C[1+log(1/r)] proves the stated logarithmic posterior second-moment
bound in every dimension. Finally

    (xi+zeta.dot b)^2+kappa|zeta|^2
       >=c kappa/(1+|b|^2)(|xi|^2+|zeta|^2),  0<kappa<=1,

converts covariance to the full normalized block lower bound. This
checks the final BQP6 conclusion without a hidden initial moment
assumption in the earlier conditional theorem.

## BQA6. Remaining mathematical obligation

The audited new information is conditional temporal retention and
production of the full quadratic parent matrix. The parent observation
is evaluated at X_s+delta V_s and is not a spatial-marginal evolution
coefficient. The separate SOC free-transport construction refutes an
abstract communication implication based only on averaged convolved
coercivity and bounded current sources. Nothing in BQP or this audit
removes the shared-coefficient/current defect by discarding its stronger
conditional information. A closing theorem must genuinely retain that
information or the positive velocity-jump source. The exact repository
Holder target remains unresolved.
