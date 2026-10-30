# The sharp Gaussian observation scale for small-mark perturbations

Date: 2026-10-30. Author: /root/fixed_cutoff.
Status: complete analytic theorem and matching endpoint countertest;
author reconstructed; independent audit requested.

This improves CGC's Gaussian comparison from a transportation estimate
to the natural kinetic scale delta^(1+sigma). It pays the approximation
side of the fixed-cutoff tag problem, but does not yet pay a tag modulus.

## SGM1. Actual-law statement

Fix d>=1, 0<sigma<2 and positive stable constants. Let P_delta be an
EXISTING conservative kinetic semimartingale law with an initially
measurable bit I and phase (X0,V0), satisfying

    X'=V,
    no continuous velocity martingale,
    zero symmetric-truncation drift,
    k_t(w)=k_t(-w),
    lambda<=k_t(w)<=Lambda,
    k_t(w)=c on |w|>delta,       0<delta<=1.             (SGM1.1)

Here c lies in the fixed stable interval. The small-mark coefficient
may depend on the entire retained past. No moment, density, Markov
property or uniqueness is assumed. Let P0 be the free scalar c-stable
kinetic law from exactly the same initial tagged phase probability,
with its stable noise independent of that initial probability.

For h>0 let G be an independent standard d-dimensional Gaussian. At
every T>0,

    TV(Law_(P_delta)(I,X_T+hG), Law_(P0)(I,X_T+hG))
       <=C min{1,
             delta^(2-sigma) h^(-(2-sigma)/(1+sigma))}.  (SGM1.2)

Here TV is the supremum over measurable events; a factor two changes
the bounded-test convention. C depends on d,sigma,c,lambda,Lambda.
The proof below even bounds its untruncated analytic expression
independently of T, by integrating a convergent kernel over (0,infinity).

The SAME estimate holds for the joint observation (I,U,X_U+hG),
where U has any prescribed probability distribution on a finite
nonnegative time interval and is independent of the paths. In
particular it holds for the normalized spatial occupation on any
buffered time strip. It also holds after conditioning on any initial
or retained-past event, with the same constant, provided the scalar
comparison starts from that conditional initial phase law.

Equivalently, with theta=(2-sigma)/(1+sigma)>0, the error is

    C min{1,(delta^(1+sigma)/h)^theta}.                 (SGM1.3)

Thus uniform Gaussian-observed convergence follows whenever
h_delta/delta^(1+sigma)->infinity, a much finer observation scale than
the direct path-coupling threshold h_delta/delta^(1-sigma/2)->infinity.

## SGM2. The exact scalar backward spatial test

Normalize c_(d,sigma)>0 by

    integral (1-cos(eta.w))|w|^(-d-sigma)dw
                                      =c_(d,sigma)|eta|^sigma.

Let q_tau be the density of the free scalar integrated-velocity noise
over duration tau. Its characteristic is

    hat q_tau(xi)
      =exp[-c c_(d,sigma) tau^(1+sigma)|xi|^sigma/(1+sigma)].

Let g_h be the Gaussian density of covariance h^2 I. For a bounded
Borel spatial test phi with ||phi||_infinity<=1, put

    F_tau=q_tau*g_h*phi,                  F_0=g_h*phi.

The exact scalar backward kinetic test is

    u(s,x,v)=F_(T-s)(x+(T-s)v),           0<=s<=T.      (SGM2.1)

No differentiation of an original coefficient is involved. At tau>0,
the scalar heat-kernel scaling gives

    ||D_x^2 F_tau||_infinity
      <=C min(h^(-2), tau^(-2-2/sigma)).                (SGM2.2)

For completeness, the scalar stable density has integrable second
derivatives. One proof writes it as a mixture of Gaussian densities
using the positive sigma/2-stable subordinator; the L1 second derivative
of a Gaussian is bounded by its inverse variance. The subordinator has
a finite inverse first moment, as follows from

    E S^(-1)=integral_0^infinity E exp(-rS)dr
            =integral_0^infinity exp(-a r^(sigma/2))dr<infinity.

Scaling then gives the stable bound in (SGM2.2); differentiation of g_h
instead gives its Gaussian bound. The contraction of convolution in
L1 and Linfinity proves the minimum. This argument uses only scalar
constant-coefficient densities.

## SGM3. Exact actual-law Duhamel without a velocity first moment

Set H_s=X_s+(T-s)V_s. Semimartingale integration by parts gives

    dH_s=(T-s)dV_s.

Apply Ito's formula to the bounded smooth function F_(T-s)(H_s).
The explicit time derivative cancels the scalar c jump generator
because partial_tau F_tau=c tau^sigma L_0 F_tau, where L_0 has
multiplier -c_(d,sigma)|xi|^sigma. The actual remaining drift is exactly

    (1/2) integral_(|w|<=delta)
       [F_tau(H_s+tau w)+F_tau(H_s-tau w)-2F_tau(H_s)]
                                 [k_s(w)-c]nu(dw),     tau=T-s. (SGM3.1)

Pairing the ORIGINAL even mark retains every truncation contribution.
If one changes truncation in H, its extra bounded-annulus first moment
is zero by oddness. No first moment of the unbounded large-mark tail
is used. The cancellation is taken BEFORE expectation, so no integral
of |V_s| appears.

For fixed h, the test and its derivatives are bounded. Localized Ito
passes to the endpoint because its time derivative and paired scalar
generator are integrable on a finite horizon, and the remaining
drift has the integrable bound below. The bounded field plus that
integrable drift makes the localized martingale a true integrable
martingale. Consequently

    E_(P_delta)(g_h*phi)(X_T)
       -E_(P0)(g_h*phi)(X_T)
      =E_(P_delta) integral_0^T [the expression (SGM3.1)]ds. (SGM3.2)

The initial terms agree exactly: F_T(X0+TV0) is the free scalar
conditional expectation from that same initial phase. This proof
is valid for a history-dependent small-mark row.

Taylor's centered bound and (SGM2.2) give, pathwise,

    |(SGM3.1)|
      <=C delta^(2-sigma) tau^2
                                min(h^(-2),tau^(-2-2/sigma)). (SGM3.3)

This is the main gain over coupling. The scalar propagator smooths
the receiving spatial test during its whole remaining flight.

## SGM4. Integrating the kinetic smoothing scale

Put tau_h=h^(sigma/(1+sigma)); fixed scalar normalization constants
can be absorbed into C. Then

    integral_0^infinity tau^2
                    min(h^(-2),tau^(-2-2/sigma))dtau

    <=h^(-2) integral_0^(tau_h) tau^2 dtau
                          +integral_(tau_h)^infinity tau^(-2/sigma)dtau

    =[1/3+sigma/(2-sigma)] h^(-(2-sigma)/(1+sigma)).     (SGM4.1)

The upper integral converges precisely because sigma<2. Combining
(SGM3.2)--(SGM4.1) proves the bounded-test version of (SGM1.2).

To retain I, disintegrate at the initial sigma field and use a separate
bounded Borel terminal test for each value of I. The bound is uniform
over the resulting conditional initial probabilities and coefficient
histories. Multiply by each tag mass and sum; their masses add to one.
This proves total variation of the JOINT tagged observation, not merely
of its untagged spatial projection.

For a time observation U, do the same at each fixed terminal time
with the time section of the chosen bounded joint test, then integrate
over U's prescribed distribution. No time derivative of that bounded
test is required. The estimate is therefore valid for spatial
occupation with its time coordinate retained.

## SGM5. Exact sufficient tag criterion at the kinetic cutoff scale

CGC2 gives a strictly positive free scalar Bayes risk r_* on every
buffered observation interval, from any fixed initial probability
with both tag masses positive. It remains positive after Gaussian
randomization. The uniform compact-initial-data lower bound recorded
there can be used for sharp families.

It follows from (SGM1.3) that an actual scalar-large-mark tagged family
would be impossible if, for some h_delta,

    h_delta/delta^(1+sigma)->infinity,
    Risk_(P_delta)(I | U,X_U+h_delta G)->0.              (SGM5.1)

For example, h_delta=delta^((1+sigma)/2) would pay the scalar comparison
with error O(delta^((2-sigma)/2)).

This REPLACES CGC3's coarser sufficient comparison scale. CGC's strong
path coupling remains independently useful. Neither result gives the
second condition in (SGM5.1).

Indeed combining the currently explicit DLS classifier bound with
(SGM1.3), at h=exp(-s), gives only

    C exp(C T delta^(-sigma))[ell(s)/s]^theta0
       +C delta^(2-sigma) exp(s(2-sigma)/(1+sigma)).     (SGM5.2)

For the second expression to vanish, eventually
s<=(1+sigma)log(1/delta). The first guaranteed bound then diverges,
exactly as in CGC3. Thus the better kinetic comparison scale still
does not close the exponential cutoff information loss. This is
a limitation of the proved upper bounds, not a lower bound on the
actual classifier risk.

## SGM6. The observation scale is sharp, including downward scalarization

ETV, cutoff_scalar_weak_limit_endpoint_tv_obstruction.md,
d70df412a5bc5bc4e0d5bc7834fce32bae6dfc58, with its independent audit
855e8731b8b3f8e176e01c235a9f6aa678100f47, gives a fixed-time terminal
Fourier discrepancy at frequency xi_delta=delta^(-1-sigma), using
one smooth annulus and one burst of duration delta^sigma.

Gaussian convolution multiplies this tested cosine discrepancy by

    exp[-h_delta^2 xi_delta^2/2].

Thus if h_delta/delta^(1+sigma) stays bounded, that family has a
uniformly positive Gaussian-observed discrepancy along a subsequence.
This already proves sharpness of the scale in the general scalar-large-
mark class.

Here is the modification giving the SAME conclusion with k_delta>=c,
so it also tests downward scalarization. Keep ETV's nonzero smooth
even annular rho, terminal cutoff theta, H_delta=delta^sigma,
xi_delta=delta^(-1-sigma), and phase

    psi_delta(t,x,v)=xi_delta[x1+(T-t)v1].

Replace its kernel by

    k_delta^+(t,x,v,w)
      =c+epsilon theta((T-t)/H_delta)
                         [1+cos(psi_delta(t,x,v))]rho(w/delta). (SGM6.1)

It lies in [c,c+2epsilon], is scalar on |w|>=delta, and has a literal
actual construction: additive c-stable noise plus Poisson proposals
of intensity 2epsilon theta((T-t)/H_delta)rho(w/delta)nu(dw)dt,
accepted with probability (1+cos psi_delta)/2. It agrees with the
free scalar path unless at least one such proposal occurs.

Write B=R_rho B_theta as in ETV3. The expected total proposal count
is 2epsilon B. For every bounded path test of absolute value at most
one, the actual/free expectation discrepancy is therefore at most
4epsilon B. The pathwise differences obey the same ETV bounds, with
this factor two in the expected count.

Use ETV4's scalar backward test, with a0=c. Define its same positive
W(u) and A_*=integral_0^1 W(u)du. The EXACT terminal identity is now

    Delta E exp(i xi_delta X_T,1)
      =-epsilon A_*/2
       -epsilon integral_0^1 W(u) E_+ exp(i psi_delta(t_u,Z_(t_u)))du
       -(epsilon/2) integral_0^1 W(u)
                              E_+ exp(2i psi_delta(t_u,Z_(t_u)))du,
    t_u=T-H_delta u.                                   (SGM6.2)

For the free law both phase expectations at frequencies xi_delta and
2xi_delta are bounded by b_delta=exp(-c_T xi_delta^sigma)->0,
uniformly over u and over the fixed initial probability. The path
coupling therefore bounds each actual expectation by
b_delta+4epsilon B.

Choose epsilon>0 within the desired strict upper stable contrast and
also epsilon<=1/(48B). For sufficiently small delta, b_delta<=1/12.
The sum of the two remainders in (SGM6.2) is at most

    (3epsilon/2) A_* (b_delta+4epsilon B)
                                         <=epsilon A_*/4.

Taking real parts proves

    E_+ cos(xi_delta X_T,1)-E_0 cos(xi_delta X_T,1)
                                         <=-epsilon A_*/4. (SGM6.3)

After adding h_delta G, the right side is multiplied by
exp[-(h_delta/delta^(1+sigma))^2/2]. Hence a bounded ratio
h_delta/delta^(1+sigma) does NOT guarantee convergence even when
the scalar target is the lower ellipticity endpoint and the change
is purely downward. Initial data can be fixed smooth and compact.

This sharpness is an ENDPOINT assertion. As ETV states, its burst
shrinks in time. It is not a lower bound for the spacetime occupation
comparison, and supplies neither an immutable spatial bit nor a
classical Holder counterexample.

## SGM7. The remaining possible gain

The scalar approximation cost is now known sharply for terminal
Gaussian observations in this broad actual-law class. To close the
exact research target through FAS one still needs a tag modulus at
noise scales exceeding delta^(1+sigma), or a stronger spacetime
occupation estimate that uses more than the endpoint bound.

The endpoint countertest does not prohibit the latter. A genuinely
cutoff-uniform spatial occupation overlap theorem remains a distinct
possible route.
