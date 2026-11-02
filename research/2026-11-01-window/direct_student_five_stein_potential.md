# A degree-five Student observation pays a quadratic Stein potential

Date: 2026-11-02. Author: `/root/direct_route`.
Status: exact all-prior potential bound, including gamma arbitrarily
close to one. No spatial density or favorable transport sign is claimed.

## SFP1. An observation with a second-order positive numerator

Let C_R be the normalized d-dimensional Cauchy density, let p3_R be
RDG's rational observation, and define the normalized degree-five
Student density

    p5_R(u)=((d+3)(d+1)/3)c_d
                         R^5/(R^2+|u|^2)^((d+5)/2).

It is equivalently p3_R-(R/3)partial_R p3_R. Hence its exact Fourier
transform is

    p5hat_R(eta)=(1+R|eta|+R^2|eta|^2/3)exp(-R|eta|). (SFP1)

Its covariance is (R^2/3)I, and it has a finite fourth moment. The
scalar positive Stein kernel and its receiving numerator are

    tau_R(u)=(R^2+|u|^2)/(d+3),
    Q_R(u)=tau_R(u)p5_R(u)=(R^2/3)p3_R(u),
    grad_u Q_R(u)=-u p5_R(u).                       (SFP2)

The square has the particularly useful exact identity

    tau_R(u)^2 p5_R(u)
                =R^4 (d+1)/(3(d+3)) C_R(u).        (SFP3)

## SFP2. The coarser numerator is a probability convolution

Define a probability kernel J by the exponential resolvent of the
independent sum of a Cauchy process and a Brownian process:

    Jhat(eta)=1/(1+R|eta|+R^2|eta|^2/3)
       =integral_0^infinity exp(-a)
          exp(-a R|eta|-a R^2|eta|^2/3) da.

Every integrand is the transform of a probability kernel. Thus J is a
probability, and SFP1 gives the exact factorization

    C_R=p5_R*J.                                    (SFP4)

The coefficients R and R^2/3 matter: no arbitrary Student-degree
monotonicity or unproved convolution ordering is being invoked.

## SFP3. Uniform all-prior absolute-power bound

For ANY finite positive prior mu, with any extra variables carried
unchanged, set

    f=p5_R*_v mu,       q=Q_R*_v mu,       g=C_R*_v mu.

Conditional Jensen for the scalar noise posterior gives

    q^2/f <= (tau_R^2 p5_R)*mu
                           =R^4 (d+1)/(3(d+3)) g. (SFP5)

At every gamma>=1 with finite H_gamma=integral f^gamma, Holder and
g=f*J, followed by probability-convolution contraction, yield

    integral q^2 f^(gamma-2)
       <=R^4 (d+1)/(3(d+3)) integral f^(gamma-1)g
       <=R^4 (d+1)/(3(d+3)) H_gamma.                (SFP6)

At gamma=1 use equality of the masses directly. The same estimate
holds after any common positive observation of the other variables.
For the matrix q I, multiply the squared Frobenius potential by d.
Also q/f>=R^2/(d+3), since tau_R has that pointwise lower bound.

Thus this SECOND-order receiving coefficient has both a uniform positive
lower ratio and a bounded quadratic absolute-power potential, even
though its pointwise upper ratio can be unbounded. In 1<gamma<2 the
usual convex quadratic-over-power heat calculation applies: under a
common auxiliary Gaussian heat flow the potential is decreasing and
pays the weighted square gradient of q/f. This is the same elementary
convexity calculation as NSP/RACP; it does not require any moment of
the prior or a pointwise coefficient upper bound.

## SFP4. Its exact physical placement and the remaining sign

For the CURRENT purely vertical observation f=p5_R*mu, the noise flux
is Z=(u p5_R)*mu=-grad_v q. Therefore, with the original collision
and source retained,

    (partial_t+v.grad_x) f=C_f+S_f
                                      -sum_i partial_(x_i v_i) q. (SFP7)

The cross term corresponds to a matrix whose x-v block is -q I/2
and whose x-x block is zero. It is not a positive diffusion matrix.
The positive potential bound SFP6 therefore does not by itself turn
SFP7 into a coercive parabolic equation or establish spatial Lgamma.

This observation is admissible for the fixed-scale RDG bookkeeping:
p5_R is everywhere positive, has finite variance, has bounded relative
Hessian, and has polynomial shift moderation. Actual bounded jumps or
the stated bounded-Gaussian-clock cutoff pay its collision terms;
compact original receiving increments pay its source domination. The
same ordered base-observation limit remains necessary. Its sharper
Stein potential is an available input to a future two-scale or matrix
argument, not a replacement for that missing physical argument.
