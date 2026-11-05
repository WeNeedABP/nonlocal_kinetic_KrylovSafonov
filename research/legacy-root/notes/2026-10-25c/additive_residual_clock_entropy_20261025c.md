# Clock overlap with arbitrary additive Cauchy-scale residual noise

Date: 2026-10-25. Author: /root/solution_overlap.
Status: auxiliary derivation, author checked. This verifies the renewal
entropy route on a proper subclass already covered by additive methods;
it does not resolve the state-dependent full target class.

## ACE1. Independent convolution removes the residual density requirement

Take d=1 and sigma=1. The original velocity jump kernel is additive,
measurable in time and increment, and satisfies

    lambda |w|^(-2) <= K(t,w) <= Lambda |w|^(-2),
    K(t,w)=K(t,-w).

Two laws start at the same physical time from (x_i,v_i), i=0,1. Write
delta_x=x_1-x_0 and delta_v=v_1-v_0. Split the original process into an
independent Cauchy baseline with kernel lambda|w|^(-2) and the additive
residual with kernel K(t,w)-lambda|w|^(-2). Both pieces remain present.

The baseline has characteristic exponent pi lambda|xi|. Its contribution
to X_t is integral_0^t (t-r)dL_r, a centered Cauchy variable with scale

    a_t=pi lambda t^2/2.

The residual position contribution is independent and has the same law
under both labels. The two X_t laws are therefore translates, by
delta_x+t delta_v, of the same convolution. Relative entropy decreases
under convolution with a common independent law. Using the exact
equal-scale Cauchy translation entropy gives

    KL(Law_0(X_t) || Law_1(X_t))
      <= log[1+(delta_x+t delta_v)^2/(pi^2 lambda^2 t^4)]. (ACE1.1)

No upper bound, smoothness, entropy bound, or absolute continuity of the
residual position law is required. The baseline convolution supplies the
necessary absolute continuity. This step uses additivity: for a general
state-dependent residual, its accepted increments depend on the baseline
path, so it cannot be treated as a common independent convolution channel.

## ACE2. Actual exponential reset records have finite joint entropy

Let S be an independent rate-q exponential clock and let U have a fixed
receiving density H, independent of the original process and S. At S reset
the velocity to U and record (S,X_S,U), restricting to S<T. This is the
ordinary first-reset law; before S all original baseline and residual jumps
are retained. Let mu_i denote its subprobability law, of mass

    p_T=1-exp(-qT).

The normalized two joint laws have equal time and U marginals, so the
relative-entropy chain rule and ACE1.1 yield

    D_T=KL(mu_0/p_T || mu_1/p_T)
      <= (q/p_T) integral_0^T exp(-qt)
          log[1+(delta_x+t delta_v)^2/(pi^2 lambda^2 t^4)]dt.
                                                               (ACE2.1)

Use 1+(a+b)^2 <= (1+2a^2)(1+2b^2), and enlarge each resulting time
integral to (0,infinity). The elementary identities

    integral_0^infinity log(1+A^2/t^4)dt=pi sqrt(2A),
    integral_0^infinity log(1+B^2/t^2)dt=pi B,

follow by scaling and integration by parts. They give

    D_T <= (q/p_T) [
          2^(3/4) sqrt(pi |delta_x|/lambda)
                 +sqrt(2)|delta_v|/lambda ].        (ACE2.2)

Thus the joint reset clock-position-velocity laws have common mass

    mass(mu_0 wedge mu_1)
       >=p_T[1-sqrt(1-exp(-D_T))]
       >=(p_T/2)exp(-D_T).                           (ACE2.3)

The first inequality is the KL--Hellinger--total-variation calculation
recorded in RCE1. It applies directly to the joint clock record and needs
no separate conditional clock estimate.

For spatial and velocity displacement tending to zero, ACE2.2 shows D_T
tends to zero and ACE2.3 tends to the full successful-record mass p_T.
The singular density ratio as S approaches zero need not be bounded; its
averaged logarithmic cost is finite.

## ACE3. Finite state-dependent residuals and localization losses

One can further add a nonnegative state-dependent jump kernel J with
uniformly bounded total rate int J(t,x,v,w)dw<=M. The original additive
noise above remains unchanged. Use an independent rate-M proposal clock
and thinning for J. On the event of no such proposals before T, of
probability exp(-MT), the full law follows the additive process exactly.
This event provides an actual sublaw, not a replacement generator.
Therefore the two full reset-record laws have common mass at least

    exp(-MT) p_T[1-sqrt(1-exp(-D_T))].                (ACE3.1)

If a record is additionally removed on a spatial/velocity exit or by a
legitimate pre-reset likelihood cap, its common mass decreases by at most
the sum of the two removed record masses. This is a measure-theoretic
subtraction statement; the necessary local exit and cap budgets must be
verified in the intended source cylinder. In particular the bounded-source
reset likelihood is not asserted globally for unbounded velocity.

The finite-rate argument cannot be applied to the full state-dependent
stable residual: its total activity is generally infinite, and the no-
proposal probability would collapse to zero. ACE1 handles an infinite
residual only because that residual is additive and independent of the
baseline. These are the exact two structural limitations of this positive
clock-overlap calculation.
