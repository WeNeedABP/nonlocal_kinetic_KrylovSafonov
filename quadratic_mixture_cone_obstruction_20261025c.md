# The modulation example defeats every fixed transport-dissipative cusp mixture

Date: 2026-10-25. Author: `/root/signed_transport`.
Status: consequence of FQB and FQM, under their smooth scalar-rate scope.
This concerns fixed instantaneous functionals, not the exact target.

Let E_even and E_odd be respectively the even and odd terms in FQB1.1,
and consider

    E_(alpha,beta)=alpha E_even+beta E_odd,
    beta>=alpha>=0, beta>0.

The coefficients are fixed as the sequence N tends to infinity. They may
depend on sigma and on a previously fixed ellipticity contrast.

## QMC1. This is the transport-dissipative cone

For constant mass m and mean b=0, direct Fourier differentiation gives

    (E_(alpha,beta))_transport'
       =-m(1+sigma)sum_(n!=0)|n| integral
          [beta-alpha sign(n)sign(xi)]|Pi_n(xi)|^2
                                      |xi|^(-2-sigma)d xi.

Thus beta>=alpha>=0 gives the favorable sign on both frequency quadrants.
Within the nonnegative-alpha mixtures, beta>=alpha is also necessary
for an all-profile sign, since a smooth small posterior perturbation can
be localized to either quadrant. No claim about arbitrary nonquadratic
functionals is made.

FQM3 actually bounded the sum without the quadrant bracket. Therefore its
scaled centered posterior field obeys

    |(E_(alpha,beta))_transport'|
                   <=C(alpha+beta)N^(1-kappa(1+sigma)) -->0.

## QMC2. The same fixed contrast selects an adverse collision for all mixtures

By the two component calculations in FQB, the bounded-jump collision
potential is

    U_(alpha,beta)=alpha L_a/pi+beta H_aF_a,

with a remainder bounded by C(alpha+beta)Lambda(M+M2). Use the same
duty-cycle field and the same selected source rates as FQM5. On its scaled
central low plateau, the coefficient of log N/pi is

    alpha(f_min+kappa)-beta bar f<0.

The global pointwise upper coefficient on the posterior support is at
most alpha(kappa+1)+beta. Let

    A=[integral chi da][(2pi)^(-1)integral psi dtheta]>0.

Then

    integral a_N pi_tilde^N U_(alpha,beta)
       <= {lambda M[alpha(kappa+1)+beta]/pi
             -(Lambda-lambda)f_min A
                 [beta bar f-alpha(f_min+kappa)]/pi}log N+O(1).

For alpha>0 put t=beta/alpha>=1. The ratio

    R(t)=(kappa+1+t)/(t bar f-f_min-kappa)

has strictly negative derivative: its numerator after differentiation is
-f_min-kappa-bar f(kappa+1). Therefore its maximum on t>=1 is R(1).
For alpha=0 the corresponding ratio is 1/bar f, the t=infinity limit.
Consequently the single fixed contrast condition

    Lambda/lambda>
       1+ M(kappa+2)/[f_min A(bar f-f_min-kappa)]

already suffices for every beta>=alpha>=0, beta>0. This is exactly FQM5.3
with its stated C_sel. At that contrast, each fixed mixture in the cone
has collision derivative tending to positive infinity along the same
smooth centered sequence, while its physical transport derivative tends
to zero and its moments stay bounded.

Hence changing only the fixed coefficient between these two critical
quadratic terms cannot restore an instantaneous moment-paid Lyapunov
inequality at arbitrary ellipticity contrast. Time integration or a
different functional must account for the reweighting mechanism.
