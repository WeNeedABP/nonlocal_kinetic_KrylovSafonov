# An actual continuous-source-clock model retains half of the logarithmic entropy

Date: 2026-11-02. Author: /root/entropy_dissipation.
Status: complete auxiliary stochastic calibration; independent audit requested.
This is NOT a kinetic target law: it has Brownian motion and atomic resets,
and no whole kinetic velocity graph. It tests only an implication from
canonical same-source clock continuity and moment bounds to entropy payment.

## RSC1. A stationary Markov law with the actual Poisson source

Let X move as standard Brownian motion between independent Poisson events
of rate lambda>0, and reset X to zero at every such event. Its generator is

    L f(x)=(1/2)f''(x)+lambda[f(0)-f(x)].

Set a=sqrt(2 lambda). The probability density

    m(x)=(a/2) exp(-a|x|)

is invariant: distributionally (1/2)m''=lambda m-lambda delta_0, so
L^*m=0. Equivalently construct a stationary path using a two-sided
Poisson reset process and independent Brownian increments; the time since
the last reset is exponential(lambda), and the Gaussian mixture has
the displayed density. The future is Markov at actual reset times and
inverse local-time levels.

The source tag used below counts only events in (0,t], so its horizon
count N_T is finite and has all Poisson moments. The stationary two-sided
tag will be used only for an explicit comparison. Set c=1/h and

    T_h(t)=c sum_(0<tau<=t) exp(-c(t-tau)),
    a_h(t,x)=E[T_h(t)|X_t=x].

The true source characteristic is beta(dt,dx)=lambda dt delta_0(dx).

## RSC2. The canonical reverse compensator is continuous and has the right source

Use Brownian symmetric local time L_t^0, normalized by

    L_t^0=lim_(epsilon down to 0)
              (2 epsilon)^(-1) integral_0^t 1_(|X_s|<epsilon)ds.

It is continuous; resetting jumps do not add local-time atoms. Stationarity
and the occupation-density formula give E dL_t^0=m(0)dt. Therefore

    C_t=[lambda/m(0)]L_t^0=sqrt(2 lambda)L_t^0             (RSC1)

has EXACTLY the genuine post-reset phase characteristic beta. Source
sampling and C sampling both have the same actual future kernel from
state zero, by Markov stopping-time independence. For any bounded strict
future test their integrals consequently agree. In reversed time C is
continuous and predictable, so this is precisely the predictable-
compensator identity for the reversed reset count.

All finite clock moments are paid. Pathwise
sup|X_t|<=|X_0|+2sup|W_t| on [0,T]. Tanaka's formula bounds L_T^0 by
2sup|X|, a Brownian stochastic-integral maximum, and N_T sup|X|.
Stationary Laplace moments, Brownian maximal moments, and Poisson moments
therefore give E(C_T)^p<infinity for every finite p. This calibration
does not merely posit a continuous clock with an unrelated characteristic.

## RSC3. Exact stationary tag posterior

For the auxiliary stationary tag T_h^infinity counting all past resets,
let A be the age of the last reset. Given A=r, the current Brownian position
has density p_r(x)=(2 pi r)^(-1/2) exp(-x^2/(2r)). The earlier tag before
that reset has mean lambda and is independent of the current Brownian
segment. Consequently its recent weighted density is

    n_h^infinity(x)
      =lambda(lambda+c) integral_0^infinity
                               exp(-(lambda+c)r)p_r(x)dr
      =lambda sqrt((lambda+c)/2) exp(-b_h|x|),
    b_h=sqrt(2(lambda+c)).                              (RSC2)

Dividing by m gives the explicit posterior

    a_h^infinity(x)=A_h exp(-(b_h-a)|x|),
    A_h=sqrt(lambda(lambda+c)).                         (RSC3)

The elementary Gaussian resolvent used here is
integral_0^infinity exp(-q r)p_r(x)dr
                 =(2q)^(-1/2)exp(-sqrt(2q)|x|).
It can be checked by solving the one-dimensional resolvent equation
and its derivative jump at zero.

## RSC4. The finite-horizon actual tag has the same buffered asymptotics

For the actual tag starting at zero at time zero,

    n_h(t,x)=lambda(lambda+c) integral_0^t
                           exp(-(lambda+c)r)p_r(x)dr
              -lambda^2 exp(-ct) integral_0^t exp(-lambda r)p_r(x)dr.
                                                               (RSC4)

Indeed, conditional on last-reset age r<t, the pre-reset expected tag
equals lambda[1-exp(-c(t-r))]. Its contribution after the current reset
is (lambda+c)exp(-cr)-lambda exp(-ct). If no reset occurred after zero,
the actual tag is zero. Integrating the last-reset density proves RSC4.

At the source state x=0, the Gaussian resolvent tail bound gives uniformly
for t in [t0,T], t0>0,

    g_h^src(t,0)=a_h(t,0)=A_h+O_(lambda,t0)(exp(-t0/h)).   (RSC5)

This is a genuine right temporal germ, since the posterior is continuous
there for each fixed h. In particular

    h g_h^src ->0,
    log(1+g_h^src)/log(1/h) ->1/2.                      (RSC6)

The source entrance atom is zero, exactly as the continuous canonical
compensator predicts. Nevertheless the source logarithm diverges.

For completeness, a_h^infinity-a_h is nonnegative and has m-integral
lambda exp(-t/h), since the old stationary tag contributes
exp(-t/h)T_h^infinity(0). Also a_h<=a_h^infinity<=A_h. Thus

    0<=integral[psi(a_h^infinity)-psi(a_h)]m dx
              <=lambda exp(-t/h) log(1+A_h).            (RSC7)

All finite-horizon entropy asymptotics below therefore follow uniformly
on buffered time strips from the explicit stationary posterior.

## RSC5. Exactly half of the source mass survives as normalized entropy

Let psi(r)=(1+r)log(1+r)-r and L_h=log(1/h). Direct integration using
RSC2--3 gives

    integral a_h^infinity log(a_h^infinity) m dx
      =lambda log A_h-lambda(b_h-a)/b_h.

The difference from integral psi(a_h^infinity)m is bounded uniformly,
because |psi(r)-r log r|<=1+2r and integral a_h^infinity m=lambda.
Hence

    integral psi(a_h(t,x))m(x)dx
                       =(lambda/2)L_h+O_(lambda,t0,T)(1). (RSC8)

There is also full state-measure convergence:

    [psi(a_h(t,x))/L_h]m(x)dx
                            ->(lambda/2)delta_0(dx).     (RSC9)

To check it, put y=b_h x. Then n_h^infinity(x)dx becomes
(lambda/2)exp(-|y|)dy, and log(a_h^infinity(x))/L_h tends to 1/2
under this fixed integrable measure. The |y| factor supplies domination;
the bounded entropy-versus-r-log-r error divided by L_h vanishes.
RSC7 transfers the limit to the actual finite-horizon tag.

Thus UNC's normalized entropy measure is Ehat=(1/2)beta on any buffered
time strip. It is not zero, despite the exact continuous source compensator.

## RSC6. Reverse dissipation is only linear in 1/h

Use the actual reverse entropy identity, including both endpoint faces.
For the stationary comparison, the source term is lambda log(1+A_h)/h,
whereas the death term is

    (1/h) integral a_h^infinity log(1+a_h^infinity)m dx.

The latter integral equals
lambda log A_h-lambda(b_h-a)/b_h+o(1): the difference
integral n_h^infinity log(1+1/a_h^infinity)dx tends to zero by the
same y=b_h x substitution and dominated convergence. Thus on a strip
I=[t0,t1],

    h E R_psi,all(I) ->lambda |I|.                      (RSC10)

The buffered finite-horizon corrections in the source, death, and two
entropy faces are exponentially small, by RSC4--7 and the bounded
derivative of r log(1+r) on [0,A_h]. Therefore RSC10 concerns the actual
tag starting at zero as well. In particular

    (h/L_h) E R_psi,all(I) ->0.                         (RSC11)

All non-source remainders are bounded by this full nonnegative remainder.
The source logarithm instead equals (lambda|I|/2)L_h+O(1). Consequently
the desired source-logarithm payment cannot follow merely from canonical
same-source clock continuity, count/clock moments, or reverse entropy
identities. The additional kinetic/whole-graph structure is essential.

## RSC7. Scope retained

This example is a genuine chronology-preserving Markov model and uses its
own actual source, future kernels, continuous compensator, and tag. It
does not satisfy the original pure-jump increment-even kinetic hypotheses:
there is a Brownian component, an atomic reset, and no kinetic whole graph.
It therefore refutes only the stated abstract continuity-to-entropy
shortcut, not CRC, UNC, or the original Holder estimate. No claim is made
that its source entrance kernel is realizable under the target rows.
