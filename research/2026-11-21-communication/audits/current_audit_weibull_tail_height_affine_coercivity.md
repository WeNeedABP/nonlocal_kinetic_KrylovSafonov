# Independent audit of WTA36: tail-integral height weight and full affine row

Date: 2026-11-21 UTC. Reviewer: `/root/contact_current`.

## Exact target and conclusion

Reviewed in full:

- `../notes/particle_weibull_tail_height_affine_coercivity.md`, version 1, exact blob `b2871c04fcbef90f07a5fa9b5b36f5c694d55e43`.
- The audit uses the explicitly inherited actual HSP35 v2 interface, blob `fe42198eb3ab21c7ab8715666a791b6ec58385e8`, matching root audit `4b7feb677d0406be381122d05ae460d3480e22d3`.
- HCA36, blob `884b35e112e123bba6aae47ea8edf5cbb479d22c`, and its matching independent audit `8737ab4152727601312a69dc9cdba5eaeb7fa4f1`, were reread in this research lane before this review. WTA's new scalar calculations are reconstructed below rather than inferred from HCA.

**Result: NO_GAP_FOUND in the stated auxiliary scope.**

The exact receiving conjugate, the contrast-dependent choice of power for the entire original even row, the threshold Fubini argument, the small actual square-root reserve, and the logarithmic source estimate all check. This is not a review of a nonaffine observer estimate, a kinetic copy/material clock, or the target theorem: none is claimed by the reviewed note. Native separation and the thin observation tail in its fine-face statement remain explicit additional inputs.

## 1. Original-row power choice, including every order

Let `F_q(r)=(1+r)^q+(1-r)_+^q-2`. For `0<q<1`, concavity gives `F_q<0` on `0<r<=1`. For `r>1`, its sign changes exactly once, at

    r_q=2^(1/q)-1.

Near zero, `F_q(r)=q(q-1)r^2+O(r^4)` on any fixed interval away from one, uniformly for q in a compact positive interval. The negative part is therefore integrable against `r^(-1-sigma)` for sigma<2, and the positive part is integrable at infinity precisely in the stated range q<sigma.

For sigma>1 and q increasing to one, the negative part tends to zero. The large-r dominating numerator `C(1+r)` is integrable because sigma>1; the small-r Taylor bound handles zero separately. The limit of the positive integral is

    integral_1^infinity (r-1)r^(-1-sigma)dr
       =1/[sigma(sigma-1)].

For sigma<=1 and q increasing to sigma from below, restrict q to `[q_0,sigma)` with `q_0>sigma/2`. The negative support stays in a fixed bounded interval because `r_q` is uniformly bounded, and its small-r bound is uniform. Meanwhile the positive tail is at least `r^q/2` beyond a fixed large radius. Its integral diverges as `(sigma-q)^(-1)` times a factor tending to one. This includes sigma=1. Hence one can indeed choose a structural q with

    sigma/2<q<min(sigma,1),
    lambda P_q-Lambda N_q>0.

The proof retains both parts of the original coefficient interval. It does not use the sign of the constant-row fractional power operator as a substitute for an even-Pucci bound. The contrast-dependent q may be close to `min(sigma,1)`; no uniform margin from that endpoint is claimed.

## 2. Tail identity, hazards, and convex square root

Set p=1/q, u=1+epsilon H, and `T_p(u)=int_u^infinity exp(-r^p)dr`. The substitution `a=r^p` gives

    exp(u^p)T_p(u)
       =(1/p) int_0^infinity exp(-z)(u^p+z)^(q-1)dz.

This is W5 exactly, with an auxiliary mean-one exponential variable. Its role is only a scalar integration identity, not a change to the actual law or to a physical receiver.

Since the exponent q-1 is negative and its power is convex, Jensen and monotonicity give both hazard bounds in W6. Direct differentiation also gives

    g'=-epsilon exp(-u^p)/T_p(1),
    g''=epsilon^2 p u^(p-1)exp(-u^p)/T_p(1)>0,
    g g''/(g')^2=E(1+E/u^p)^(q-1)
                   >=(1+u^(-p))^(q-1)>=2^(q-1)>1/2.

Thus `(sqrt(g))''>=0`, including for p>2 when sigma is small. The argument does not rely on the quadratic-exponential weight's p<=2 convex-root threshold; the integrated tail is essential here.

The bound `-g'<=c_p epsilon` is attained at H=0 and gives `1-g(H)<=c_p epsilon H`. The exact square-root identity in W8 then proves the true-receiver Hellinger-square bound with coefficient one. Its continuous quadratic-variation counterpart has the correct factor one half.

## 3. Exact minimizer and its boundary

Write `a=u^p+z` and `r(a)=max(1,a_+^q)`. Differentiating the actual receiving objective gives

    exp(z)(-g'(Y))=(-g'(H)),

at an interior minimizer. Therefore its candidate satisfies `(1+epsilon Y)^p=u^p+z`. Strict convexity of g proves it is the unique minimizer when this quantity exceeds one, and otherwise the derivative is nonnegative at the true lower endpoint Y=0. Thus `1+epsilon Y=r(a)` exactly. No negative receiving height is used.

For `psi=r-1`, integration by parts gives for every real a

    E psi(a+E)=psi(a)+exp(a)T_p(r(a)).

For a<1, the first term is zero, and the same formula follows directly by shifting the exponential integral to its threshold `1-a`. Substituting the exact minimizer into the objective gives

    f_H(z)=kappa(u) {E psi(u^p+z+E)-E psi(u^p+E)}.

This reconstructs W14 including the lower-height branch. It also gives `f_H(0)=0` and `f_H'(0)=1`.

The sharper global negative bound in W15 checks as written. For y>=1 and a>=0,

    psi(y)-psi(y-a)
       <=y^q-(y-a)_+^q<=a y^(q-1).

For a/y<=1, the last inequality is `1-(1-a/y)^q<=a/y`, which holds because `t^q>=t` on `[0,1]`. For a/y>1 it is immediate. After the exponential average the exact identity `kappa(u)E(u^p+E)^(q-1)=p` gives `f_H(-a)>=-pa`. For positive a, concavity of `y^q` gives `0<=f_H(a)<=a`. These are global bounds on f, not a uniform incremental Lipschitz bound between arbitrary shifted arguments. W16 correctly allows its maximal derivative to grow with u.

## 4. Full even row and threshold interchange

At a sender y>=1, write

    psi(a)=a_+^q+R(a),
    R(a)=-min(a_+^q,1).

Since `R(y)=-1` is its global minimum, both receiving differences of R are nonnegative. Its paired increment can therefore be discarded only in the favorable direction. Applying the actual bounds lambda and Lambda to the positive and negative power pair, then using polar coordinates, gives exactly the constant

    (1/2) int_(S^(d-1)) |theta_1|^sigma dtheta

times the positive contrast reserve `lambda P_q-Lambda N_q` and `|zeta|^sigma y^(q-sigma)`. This holds for every admissible even row; it remains true if that row depends on hidden source variables or on the mark direction.

The possible singularity at y=1 is material, and the reviewed note pays it. The extra R contribution after projection is

    int_(y-1)^infinity [1-(y-r)_+^q] r^(-1-sigma)dr.

For y near one, the part just above `r=y-1` has numerator bounded by `C[r-(y-1)]`; the remainder has an integrable stable tail. Its possible growth is bounded by a constant, `1+log_+(1/(y-1))`, or `1+(y-1)^(1-sigma)`, according as sigma<1, sigma=1, or sigma>1. At `y=u^p+E`, the lower bound `y-1>=E` makes every one of these quantities integrable under the exponential law because sigma<2. The event y=1 has zero probability even at H=0.

The positive and negative power parts themselves have integrals bounded by constants times `y^(q-sigma)<=1`, with q<sigma. Thus both signs admit the interchange, with the full bounded original row still inside. This verifies W17 for an ordinary paired principal value, not a formal cancellation of infinities.

Finally,

    kappa(u) E(u^p+E)^(q-sigma)
       >=p u^(p-1)(u^p+1)^(q-sigma)
       >=c u^(p(1-sigma)),

by the stated hazard lower bound and Jensen for the negative power q-sigma. The large-height deterioration for sigma>1 is real and explicitly retained.

## 5. Actual reserve, source, and fine-face scope

The HSP height coordinates `H_R=RH/(R+H)` have drift at most A, favorable singular drift, and no physical action from that singular control. Composing with decreasing convex g and sqrt(g) gives the displayed positive reserve at every declared state/control. Uniform convergence of g(H_R), sqrt(g(H_R)), and -g'(H_R) follows from compact-height convergence plus their vanishing high-height tails. Nonnegative jump and singular debits pass by Fatou. This is the same legal limiting mechanism as HCA, now with the bounded derivative `c_p epsilon`.

The total reserve is at most

    E[1-g(H_s)]+A E int_s^T[-g'(H_t)]dt
       <=c_p epsilon [E H_s+A m(T-s)].

This does not presume that singular activity is carried by the particle's current state, and does not presume uniform integrability of finite-stage receiving heights. Any actual stopping/exit convention must remain the one of the HSP cohort used in the application.

For the source, the tail bound gives `u^p<=C_p(1+Q(H))`, hence `b(H)<=C_p epsilon(1+Q(H))^(1-q)`. With `w_i=g beta_i<=g`, one has `Q(H)<=log(1/w_i)` and total weighted mass D. The concavity computation in WTA is correct and Jensen on the unweighted base of mass m proves W22. The negative source is therefore sublinear in `log(m/D)` but is not a constant-slope exponential source.

The fine-face conclusion uses the actual supplied separation and a stretched-exponential observation tail. At `H=kappa_0 log(1/e)`, the weight is bounded by `C exp[-(1+epsilon H)^p]`, with p>1; hence it has every fixed power of e for fixed epsilon. A Student or stable observation has its own polynomial noise term, which cannot be removed by this weight. An own-height phase gap is not automatically a spatial gap.

## Remaining exact obligation

The reviewed theorem supplies a full original-row affine log-observation coercivity with a small actual Hellinger reserve. It does not compare that coercivity with a shrinking kinetic observer's material or covariance derivative. For example, Gaussian dilation has quadratic scores while the affine positive term has order sigma<2. A semiconvex remainder estimate, a full observer identity, source/exit payment, and a native carrier application remain separate mathematical obligations.

The audit is an independent mathematical reconstruction, not machine formal verification and not a completed target proof.
