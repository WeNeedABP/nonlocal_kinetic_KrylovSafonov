# Early-current Hessian integration by parts and its unpaid prior color

Date: 2026-10-26. Author: `/root/fresh_target_attack/parabolic_fiber`.
Status: exact auxiliary identity and short-time initial-entropy obstruction
to a Gamma/source-only early payment; fresh whole-file review found no gap.
No full FCE closure or Holder conclusion is asserted.

Complete inputs read: FCE
`finite_clock_colored_entropy_balance_20261026.md`, frozen
`87305722832578d82b6424218b79195bf85bb924`, and SCB
`solution_color_clock_bridge_20261026.md` in its complete current form.
The calculation below does not repeat SCB's energy-paid color replacements.

## EHS1. Exact Brownian integration by parts at a current interval

Fix the FCE pre-prior P, q, amplitude a and positive copied covariance C.
For 0<s<q put rho=q-s and, conditionally on the hidden prestate z,

    H_rho=P_rho T_z,
    A=H_rho'(B_s),   A'=H_rho''(B_s),
    Z_s=(y,v+H_rho(B_s)),
    O=Z_s+G,   G~Normal(0,2a[C+rho E_v]),
    zeta=E[F(z')|z,B_s],   b=partial_B zeta,
    m(O)=E[zeta|O].

The external Gaussian G is independent of the prestate and current Brownian
mark. All expectations below include these variables. The source-state
dependence of T is frozen; no derivative of that dependence is taken.
Write p for the law density of O and

    kappa=A^2/2,
    K=p Cov(kappa,zeta|O).

The exact Hessian pairing is

    H_s:=2 integral K m_vv
       =E[A^2(zeta-m)m_vv].                       (EHS1.1)

Gaussian integration by parts in B_s, holding the prestate and G fixed,
gives

    H_s=E[(A B_s/s-A')(zeta-m)m_v]
                  -E[A b m_v]+E[A^2 m_v^2].      (EHS1.2)

Indeed `partial_B m_v=A m_vv` and
`partial_B[A(zeta-m)]=A'(zeta-m)+A b-A^2m_v`.
Apply `E[u(B_s)partial_B w(B_s)]=
E[(B_s u/s-partial_B u)w]` to `u=A(zeta-m)`, `w=m_v`.
For fixed s,rho>0 and positive Gaussian covariance, localization followed
by Gaussian moment bounds justifies this identity for the bounded FCE
color; one may first use finite smooth priors and then its usual Gaussian
posterior approximation.

The full instantaneous interpolation current in FCE4.3 is

    -E[(A^2-2a)m_v^2]+H_s+2E[A b m_v].

After EHS1.2 it is exactly

    2a E[m_v^2]+E[A b m_v]
                   +E[(A B_s/s-A')(zeta-m)m_v].   (EHS1.3)

Thus this integration by parts consumes the favorable A^2 diffusion term
exactly. It does not leave that coercivity available a second time.
The last term is a latent-variable Stein covariance. Its factor
`A B_s/s-A'` is not a function of O alone, so posterior centering of
zeta-m does not make it zero.

After the legitimate SCB replacement of zeta by the attached start color,
the remaining `F_pre-m` fluctuation still compares different hidden
prestates. The following example isolates that fluctuation when the
current-jump color changes vanish identically.

## EHS2. An explicit Gamma-zero initial prior with positive Hessian pairing

Take two phase points `z_0=(y_0,0)`, `z_1=(y_1,0)`, with y_0!=y_1, and
pre-prior

    P=(1-pi)delta_(z_0)+pi delta_(z_1),  0<pi<1/2.

Choose a smooth function `0<=g<=1` with bounded first two derivatives,
g(y_0)=0 and g(y_1)=1 (for example constant outside a compact interval),
and set `F(r,y,v)=g(y)`. Choose `0<c_0<c_1` and
`c(y)=c_0+(c_1-c_0)g(y)`, and use the linear frozen tail maps
`T_(r,z,q)(b)=c(y)b`. They satisfy the FCE derivative bounds uniformly.

Velocity jumps do not change F. Therefore, exactly,

    Gamma_(K_A)(F)=0,   J_q=0,
    zeta_s=F_pre in {0,1},   b_s=0.               (EHS2.1)

Let `kappa_i=c_i^2/2`, `Delta kappa=kappa_1-kappa_0>0`.
At s=0 the observation covariance is common to both components:

    Sigma=2a(C+q E_v).

Put d=z_1-z_0, `beta_v=(Sigma^(-1)d)_v`, and

    W=log[pi/(1-pi)]+d^T Sigma^(-1)(O-(z_0+z_1)/2).

The posterior color is `m=(1+exp(-W))^(-1)`, so

    m_v=beta_v m(1-m),
    m_vv=beta_v^2 m(1-m)(1-2m),
    Cov(kappa,F_pre|O)=Delta kappa m(1-m).

Consequently the continuous s=0 limit of the Hessian pairing is

    H_0=2 Delta kappa beta_v^2
                    E[m^2(1-m)^2(1-2m)].         (EHS2.2)

The expectation in EHS2.2 is strictly positive. To check its sign exactly,
write `k=log[pi/(1-pi)]<0` and `D=d^T Sigma^(-1)d>0`.
Conditionally on color 0 or 1, W is normal with mean k-D/2 or k+D/2,
respectively, and variance D. Its unconditional density is a positive
constant times

    cosh(w/2) exp[-(w-k)^2/(2D)].

Multiplication by `m^2(1-m)^2(1-2m)` leaves the factor

    -tanh(w/2)/[16 cosh^3(w/2)]

against that shifted Gaussian. This factor is odd and negative for w>0.
For k<0 the Gaussian weight at -w is strictly larger than at w. Pairing
w and -w therefore gives a strictly positive integral.

It follows that H_0>0 whenever beta_v!=0. If C_xy!=0 this holds because
d has a nonzero spatial component and zero velocity component. For the
copied stable covariance C_h in FCE, C_xy<0 almost surely for every h>0.
Thus the strict sign holds for almost every copied clock, not only on a
selected favorable covariance event.

## EHS3. Positive early interval after the actual averages

For this example, at s>0 the two Gaussian observation components have
covariances

    Sigma_i(s)=2a[C+(q-s)E_v]+c_i^2 s E_v.

Their mixture, posterior, and Hessian pairing are continuous at s=0
for fixed positive C. On a fixed current annulus `q in [epsilon,Q]`,
amplitude interval `a in [a_0,a_1]`, and `0<=s<=epsilon/2`, the vertical
Schur complement of the external observation covariance is at least
`a_0 epsilon`.

The usual one-direction Gaussian posterior differentiation consequently
gives, uniformly over C and the prior,

    integral p |m_vv| <= C/(a_0 epsilon).          (EHS3.1)

For example use `p m_vv=q_vv-m p_vv-2p_v m_v`, the Gaussian L1 second
derivative bound, and Cauchy--Schwarz with the Gaussian Fisher bounds for
the last term. Here q denotes the colored observation density in that
identity, not the clock size. Bounded kappa and color then give the same
uniform bound for |H_s|, up to structural constants.

Since the current annulus has finite intensity, dominated convergence
justifies all finite h and logarithmic-amplitude averages. In particular,
for any fixed `0<h_0<H<infinity`,

    (1/theta) E_copy integral_(h_0)^H dh
      integral_(a_0)^(a_1) da/a integral_[epsilon,Q] nu(dq)
                            integral_0^(theta q) H_s ds

converges as theta decreases to zero to the same integral of q H_0,
which is strictly positive and finite. Choose theta>0 sufficiently small,
also with theta Q<=epsilon/2. The averaged early-current Hessian pairing
is then strictly positive, while the outgoing Gamma budget remains zero.

This can also be placed on a positive physical-time interval of an ACTUAL
FCE process. Start the finite-clock dynamics from P above and use the
stated smooth scalar maps. Before its first clock event, velocity remains
zero and position is unchanged, so its conditional pre-prior is exactly P.
The probability of a previous event is O(r) as physical age r decreases
to zero. The uniform early bound EHS3.1 controls the other clock histories.
Hence the fully averaged early-current Hessian expression converges to
its positive initial value and stays positive for all sufficiently small r.
Its integral over such an r interval is positive although
`E integral Gamma_(K_A)(F)dr=0` exactly.

## EHS4. Actual PDE source and exact limitation

The observable in EHS2 is an actual FCE color: since L_A F=0,

    partial_r F+v partial_y F+L_A F=v g'(y)=-h,
    h=-v g'(y).

The finite-clock bounded-size Gaussian construction has finite second
velocity moments on bounded horizons. Thus the source's expected absolute
integral is finite, as required by FCE. The source is generally NOT bounded
on the entire velocity line. It is bounded on fixed velocity cylinders;
no unrestricted target counterexample is claimed.

The example rules out a bound of the absolute value or positive part of
this early Hessian contribution by the actual Gamma budget ALONE, even
before sending clock cutoffs to zero. Current-color replacement errors,
the martingale-color current, and first-order disclosure corrections are
already zero here. It does not rule out a signed cancellation with the
other FCE terms, a bound using the original source or the retained entropy
edges, or a solution-specific estimate with additional hypotheses.
Nor is positivity of H_s a claim that the full interpolation current in
EHS1.3 is positive. The conclusion is precisely that early-current Brownian
integration by parts is an identity exposing the prior-color Stein term,
not a new Gamma payment.

## EHS5. Transported color: a globally bounded source and smaller energy

Keep the SAME initial two-point prior P, kernel maps c(y)b, current clock
annulus [epsilon,Q], copied-clock rectangle [h_0,H], amplitude interval,
and sufficiently small early fraction theta from EHS3. All these choices
are fixed independently of the short physical horizon T below. Replace
the stationary color by

    F(r,y,v)=g(y-rv).                              (EHS5.1)

This is bounded between zero and one and is classical. Its physical
transport derivative vanishes exactly:

    partial_r F+v partial_y F=0.

Write `J_A=integral_[epsilon,Q]q nu(dq)<infinity` and `c_* =sup_y c(y)`.
For z=y-rv the current jump changes the argument of g from z to
`z-r c(y)sqrt(q)G`. Centering of G removes the first-order Taylor term.
Thus the actual FCE source `h=-L_A F` has the GLOBAL pointwise bound

    |h(r,y,v)|<= (1/2)||g''||_infinity c_*^2 J_A r^2,

and the actual outgoing energy has the GLOBAL pointwise bound

    Gamma_(K_A)(F)(r,y,v)
                   <=||g'||_infinity^2 c_*^2 J_A r^2.             (EHS5.2)

In particular, along the actual finite-clock law,

    E(T):=E integral_0^T Gamma_(K_A)(F)(r,Z_r)dr <=C T^3,
    S(T):=E integral_0^T |h(r,Z_r)|dr <=C T^3,
    ||h||_(L-infinity([0,T] x phase))<=C T^2.       (EHS5.3)

The constants depend on the fixed kernel/clock choices and g, not on T.
The finite clock range is substantive in the quadratic power r^2 above.

Let Phi_r be the expected EARLY Hessian functional, including the fixed
copy-h, logarithmic-amplitude, and current-q averages:

    Phi_r=E_actual_clock E_copy integral_(h_0)^H dh
       integral_(a_0)^(a_1) da/a integral_[epsilon,Q]nu(dq)
                                 integral_0^(theta q) H_s(r)ds.  (EHS5.4)

At r=0 this is the strictly positive quantity from EHS3. It remains
continuous from the right at zero for the transported color, as follows.

On the branch with no previous actual clock arrival, P_(r-)=P: both
starting velocities are zero and both positions remain fixed. At a current
event from z_i the terminal color is

    g(y_i-r c_i sqrt(q)G),

which converges boundedly to g(y_i)=i as r decreases to zero. Its conditional
martingale color zeta_s converges accordingly. Current state locations,
the frozen coefficient, and the external Gaussian covariance on this branch
are independent of r. Gaussian convolution and its first two velocity
derivatives therefore give pointwise convergence of the colored posterior
and its derivatives. Bounded colors supply an integrable Gaussian-score
envelope for the Hessian pairing, and EHS3.1 supplies a uniform bound after
the current/copy/amplitude averages. Dominated convergence makes this
branch's early functional converge to Phi_0>0.

For precision, the needed fixed-observation envelope follows from
`p m_vv=q_vv-m p_vv-2p_v m_v`: all colored Gaussian derivatives are bounded
by the corresponding conditional absolute Gaussian scores when |color|<=1,
and Gaussian score moments are integrable. The current state law p is fixed
on the no-previous-event branch. Thus pointwise convergence is promoted to
convergence of the integrated pairing, not only boundedness of that pairing.

The probability of at least one previous actual arrival is
`1-exp[-nu([epsilon,Q])r]=O(r)`. Its early functional is uniformly bounded
by EHS3.1 for EVERY conditional pre-prior, so that branch contributes O(r)
in absolute value. This proves

    Phi_r -> Phi_0>0 as r decreases to zero.

There consequently exist fixed T_0,c>0 such that for all 0<T<=T_0,

    integral_0^T Phi_r dr >=c T.                  (EHS5.5)

Combining EHS5.3--5 proves that no structural estimate of the form

    positive early Hessian contribution
       <=C [E(T)+S(T)+sqrt(T E(T))]               (EHS5.6)

can hold for this class with C independent of T. Fixed factors depending
on H or the amplitude width do not alter that conclusion: the right side
is O(T^2), whereas the left side is bounded below by cT. In this variant
the terminal-martingale color changes are small rather than identically
zero. SCB4's Jensen argument on this current annulus pays its specified
martingale-color replacement norm by the actual truncated Gamma; no
SCB3 stable-lower-bound hypothesis or arbitrary Hessian replacement estimate
is inferred. The direct proof above keeps the true martingale color and
does not need that replacement. EHS2 remains the distinct exact-zero-
color-change example.

This is a SHORT-TIME INITIAL-ENTROPY obstruction. It uses the fixed
nonconstant initial two-point color prior; it is not a construction from
a single initially constant color. The retained initial and other entropy
edges of FCE7 have not been paid or deleted. Their size may account for the
order-T term. The example does not refute a bound containing those terms,
the complete signed FCE balance, actual persistence estimates, or the
unrestricted Holder target.

## Verification provenance

The agent `/root/fresh_target_attack/parabolic_fiber/actual_time_variation`
separately reconstructed EHS1's signs and cancellation, EHS2's exact binary
Gaussian sign, and EHS3's early Gaussian derivative domination. It found no
gap in these component calculations and clarified the global-source scope.
The author supplied the identity and counterexample; the separate review
did not originate them. That agent subsequently reconstructed the whole
earlier file: it requested the explicit bounded-g' hypothesis, then reported
NO_GAP_FOUND at the repaired hash
`87550d6afa39f19759cdf5b27c57b94b6d8bf35a`. The transported bounded-source
variant EHS5 was added afterward. The fresh-context agent
`/root/fresh_target_attack/parabolic_fiber/ehs_fresh_audit` then read the
complete revised source at `17d44b3837bab6c7e1fdf54c8d66570a71cadd56`, FCE,
and SCB, without the previous EHS reports. It reconstructed EHS1--5 and
reported NO_GAP_FOUND in `early_noise_hessian_stein_identity_audit_20261026.md`.
Its explicit positive choice of c and precision note about SCB's own
replacement norm are incorporated above; neither changes the obstruction.
