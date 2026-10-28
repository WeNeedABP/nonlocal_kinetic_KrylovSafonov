# Actual fractional position and rank regularity from pair collision budgets

Date: 2026-10-28. Author: `/root/mixed_current`.
Status: new auxiliary consequences of the actual pair estimates PCT;
independent audit requested. These estimates do not give a density or
the rank Lusin-N property needed by CBL.

## PFR1. Quantitative pair-position concentration

Use exactly PCT's one-dimensional bounded-jump kinetic martingale with
compact initial phase support, and assume 1<sigma<2. Let J be any compact
time interval inside its horizon; constants below may depend on the
horizon and uniform velocity moments. For independent copies write
Y=X-X', W=V-V'. PCT2 and a compact mollifier positive on [-1,1] give

    int_J E[1_(|Y_t|<=r) W_t^2]dt <=C_J r.          (PFR1.1)

The actual stable lower bound, through the convex relative-velocity test
in PCT3, gives

    int_J P(|W_t|<=a)dt <=C_J a^(sigma-1).          (PFR1.2)

Therefore, for small a,r,

    int_J P(|Y_t|<=r)dt
       <=C_J [a^(sigma-1)+r/a^2].                   (PFR1.3)

Taking a=r^[1/(1+sigma)] proves

    int_J P(|X_t-X'_t|<=r)dt <=C_J r^delta,
    delta=(sigma-1)/(sigma+1)>0.                    (PFR1.4)

Only the true product-filtration stable compensator and the two convex
tests are used. In particular no spatial density, coefficient regularity,
or NVC posterior estimate is needed. The same argument, with one copy
replaced by a fixed ballistic line x_0+v_0t, bounds occupation of its
r-neighborhood; the constant then depends on the velocity offset v_0.

As r tends to zero, (PFR1.4) shows that the spatial law has no atoms for
almost every deterministic time. It does not assert absence of atoms
at every exceptional deterministic time.

## PFR2. A genuine negative-Sobolev estimate for the spatial law

Let mu_t=Law(X_t), let phi be a fixed smooth compactly supported spatial
probability density, and put p_r=mu_t*phi_r. For independent copies,

    int p_r(t,x)^2 dx
       =E[(phi_r*check(phi_r))(X_t-X'_t)].

The convolution kernel is supported in a fixed multiple of [-r,r] and
bounded by C/r. Thus (PFR1.4) yields

    int_J int p_r^2 dxdt <=C_J r^[-2/(1+sigma)].      (PFR2.1)

For every s>1/(1+sigma), consequently,

    mu in L2(J; H^(-s)(R)).                         (PFR2.2)

Here a measure is interpreted as a distribution. To verify the implication
directly, the Fourier transform of phi is bounded below in absolute value
near zero. Plancherel and (PFR2.1) bound the time-integrated Fourier mass
in |xi|<=c/r by C r^[-2/(1+sigma)]. Summing dyadic frequency annuli after
multiplication by (1+|xi|^2)^(-s) gives (PFR2.2). The strict inequality
on s is necessary for this summation; no endpoint bound is claimed.

Since 1/(1+sigma)<1/2, this improves the general H^(-s), s>1/2,
regularity of arbitrary finite measures. It still permits singular
continuous spatial laws. For example, the correlation-dimension lower
bound delta in (PFR1.4) is strictly less than one.

## PFR3. The same distributional order for the signed momentum

Let j_t be the signed measure E[V_t 1_(X_t in dx)] and j_r=j_t*phi_r,
using a nonnegative phi. Bounded jumps and compact initial support give
uniform exponential velocity moments on the finite horizon. Conditional
Cauchy and a velocity cutoff L>=1 give

    j_r^2 <=p_r E[phi_r(x-X_t)V_t^2]
       <=L^2 p_r^2
          +p_r E[phi_r(x-X_t)V_t^2 1_(|V_t|>L)].

Since p_r<=C/r, integration of the last term in x,t bounds it by
C_J r^(-1)exp(-cL). Choose L=C_0 log(e/r) with C_0 large. Then

    int_J int j_r^2 dxdt
       <=C_J [log(e/r)]^2 r^[-2/(1+sigma)],
    j in L2(J;H^(-s)(R)) for every s>1/(1+sigma).    (PFR3.1)

This is a distributional estimate, not ordinary-coordinate local L2
integrability. It therefore does not satisfy the hypothesis in CBL.

## PFR4. A quantitative time-translation bound for the actual rank

Let F(t,x)=P(X_t<=x), and let M(t)=F(t,X_t), initially only a bounded
measurable process. Let H_r be the compactly supported smoothing of the
Heaviside function from PCT and M_r(t)=E'[H_r(X_t-X'_t)]. Apart from the
null set of atomic times already excluded by (PFR1.4),

    E int_J |M-M_r|dt
       <=int_J P(|X_t-X'_t|<=C r)dt <=C_J r^delta.   (PFR4.1)

The actual regularized Rice bound PCT3.2 is

    E TV_J(M_r)<=C_J r^[-1/(1+sigma)].               (PFR4.2)

Fix a smaller buffer J inside J'. For small h>0, the fundamental theorem
for M_r and Fubini imply

    E int_J |M_r(t+h)-M_r(t)|dt
       <=h E TV_(J')(M_r).

Combining with (PFR4.1) at t and t+h and optimizing
r=h^[(1+sigma)/sigma] yields

    E int_J |M(t+h)-M(t)|dt
       <=C_J h^[(sigma-1)/sigma].                  (PFR4.3)

In particular, for every alpha<1-1/sigma, the rank belongs locally to
W^(alpha,1) in time in expectation. This follows by integrating the
translation estimate against h^(-1-alpha)dh; Tonelli then gives the
corresponding almost-sure fractional seminorm finiteness on each compact
buffer. No ordinary weak time derivative of M is produced by this argument.

## PFR5. Why this still does not give the CDF closing property

All exponents here lie strictly below an ordinary first time derivative.
Fractional Sobolev control, finite variation, or zero classical derivative
almost everywhere does not force a continuous rank path to map time-null
sets to rank-null sets. The full-support singular free example in PCT4
has finite pair crossing count and continuous singular-BV rank paths;
it already satisfies W^(alpha,1) for every alpha<1. Thus improving only
the fractional exponent, while remaining below the actual W^(1,1)
threshold, would not remove that logical obstruction.

The estimates do narrow the actual-law possibilities: spatial atoms are
absent at almost every time, the position and momentum distributions have
the negative-Sobolev bounds above, and the actual rank has the stated
time-translation modulus. The remaining requirement is a true conditional
time-trace/renormalization theorem exploiting more of the stable dynamics,
not a conclusion that follows from these energy estimates alone.
