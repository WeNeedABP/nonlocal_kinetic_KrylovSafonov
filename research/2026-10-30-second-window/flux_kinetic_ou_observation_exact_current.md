# A positive kinetic observation flow with an exact standard current

Date: 2026-10-30. Author: /root/fractional_flux.
Status: complete auxiliary construction and current identity;
independent reconstruction requested. The observation has a genuine
position blur. Its removal and the joint-blur source estimate are NOT proved.

This supplies a finite-variance, polynomial-tail observation which
cancels the transport commutator exactly along the natural age scale.
The cancellation uses a common positive generator in the FULL observed
phase. It adds no physical noise to the actual original law.

## KOU1. A stationary auxiliary Ornstein--Uhlenbeck law

Put D=2d and use phase coordinates z=(x,v). Fix a radial smooth
probability density on R^D,

    Gamma(z)=C_(D,tau)(1+|z|^2)^(-(D+tau)/2),

where tau>max(4,d sigma). Let

    A = [[(1+sigma)I,-I],[0,I]].

All its eigenvalues have positive real part, and

    ||exp(-At)||<=C_sigma exp(-t),
    ||exp(At)||<=C_sigma exp((1+sigma)t),
    tr A=d(2+sigma).                               (KOU1)

Let J be a compound-Poisson process of rate c with jump density Gamma,
and form the convergent auxiliary random sum

    Z=int_0^infinity exp(-At)dJ_t.                 (KOU2)

Its absolute convergence follows from
c int E|exp(-At)W|dt<infinity, since tau>1. The law P is symmetric,
has mean zero, finite covariance, and has every absolute moment below
tau. Its covariance is the positive definite matrix

    c int_0^infinity exp(-At) Cov(Gamma)exp(-A^Tt)dt. (KOU3)

The characteristic function and Levy measure are

    hat P(xi)=exp{c int_0^infinity
                           [hat Gamma(exp(-A^Tt)xi)-1]dt},

    nu_P(z)=c int_0^infinity
                  Gamma(exp(At)z) exp(t tr A)dt.                (KOU4)

This is the stationary law of the OU process with drift -Az and driver
J. In weak form its stationary equation is

    0=c(Gamma*P-P)+div_z(Az P).                    (KOU5)

It follows directly either from (KOU4) by differentiation under the
time integral, or from shifting the lower limit in the independent
random-sum representation. No external OU regularity theorem is used.

## KOU2. A positive density with uniform relative derivatives

For c sufficiently large, depending only on d,sigma,tau, P has a
positive C^4 density, still denoted P, and

    c0 Gamma(z)<=P(z)<=C0 Gamma(z),
    |D^j P(z)|<=C_j Gamma(z),          1<=j<=4.     (KOU6)

Here is a self-contained verification of the estimates needed below.

First, for |z|>=1, (KOU1) gives
|exp(At)z|>=C_sigma^(-1)exp(t)|z|. The Levy-density formula and
tau>d sigma therefore imply

    nu_P(z)<=C |z|^(-D-tau)
          int_0^infinity exp([d(2+sigma)-D-tau]t)dt
             <=C Gamma(z).

Restricting the time integral to [0,1] gives the matching lower bound
outside the unit ball.

Next split the Levy measure at |z|=1. Its large part is finite and has
density at most C Gamma. The elementary radial split proving
Gamma*Gamma<=C Gamma shows that the non-atomic part of the corresponding
compound-Poisson law is also at most C Gamma.

The small-part characteristic function decays at an arbitrarily high
polynomial order when c is chosen large. Indeed choose K so that
|hat Gamma(eta)|<=1/2 for |eta|>=K. The second inequality in (KOU1)
implies
|exp(-A^Tt)xi|>=C_sigma^(-1)exp(-(1+sigma)t)|xi|.
Thus, up to an additive constant, an interval of length
log(1+|xi|)/(1+sigma) contributes at least c/2 to the characteristic
exponent per unit time. Hence

    |hat P(xi)|<=C(1+|xi|)^(-c/[2(1+sigma)]).

Removing the finite large-jump part changes this bound by at most a
constant factor. All derivatives of the small-jump exponent of positive
order are bounded: its first moment is finite, and on |z|<=1 every
higher moment is bounded by that first moment. The same polynomial
bound therefore holds for every fixed derivative of its characteristic
function. Choose c/[2(1+sigma)]>D+4. Fourier inversion and integration
by parts then show that the small-part density q and its derivatives
through order four decay faster than every prescribed polynomial.
Convolving q with the large compound-Poisson law proves the upper and
derivative bounds in (KOU6).

For completeness, a uniform positive lower bound comparable to Gamma
can be obtained directly from (KOU2). The event of exactly one driver
jump in [0,1] has positive probability. Conditional on that event,
its time is uniform in [0,1], its increment has density Gamma, and
the remaining independent sum is exp(-A)Z' with Z' distributed as P.
On a fixed ball of Z' having positive probability, every transformed
and translated density exp(At tr A)Gamma(exp(At)(z-exp(-A)Z')) is
bounded below by a fixed positive multiple of Gamma(z), uniformly in
t in [0,1]. This gives the lower bound in (KOU6).

It follows in particular that P and all its positive convolutions have
bounded relative derivatives through order four. Also

    P(z+z')/P(z)<=C(1+|z'|)^(D+tau),                (KOU7)

with the reverse comparison. These facts are global; they are not
compact-set derivative bounds with an unspecified tail constant.

## KOU3. Natural kinetic dilations and the exact noise equation

Let

    delta_R(x,v)=(R^(1+sigma)x,Rv),
    P_R=(delta_R)_# P,       Gamma_R=(delta_R)_# Gamma.

The stationary equation (KOU5) and differentiation under dilation give

    [R^(1-sigma)partial_R+v.grad_x]P_R
                 =c R^(-sigma)(Gamma_R*P_R-P_R).   (KOU8)

To check its sign, the diagonal part of div(AzP) becomes
-R partial_R P_R, while -v.grad_x P becomes
-R^sigma v.grad_x P_R after dilation. Rearranging proves (KOU8).

This is a genuine forward kinetic evolution in the auxiliary age
h=R^sigma/sigma. Its additional jumps have the FULL phase density
Gamma_R and deterministic rate cR^(-sigma) at that age. Although the
integrated rate diverges at age zero, the first and second moments of
their increments are integrable there. The compensated or absolutely
convergent small-scale sum constructs the evolution from a point mass
at age zero directly. Equivalently, (KOU2) gives its law by scaling.

The observation's velocity scale is R and its position scale is
R^(1+sigma). It has finite velocity and position variances with exactly
these respective squared orders.

## KOU4. Exact cancellation of the observed original current

Let an actual old population satisfy, on the admitted physical strip,

    partial_t mu+div_x(V mu)=L_k^*mu+S.

Convolve it in ALL phase variables with P_R and write m_R=P_R*mu.
Its actual observed current is

    J_R=P_R*(V mu)=y m_R-A_R,
    A_R=(z_v P_R)*mu.                              (KOU9)

Here y denotes displayed velocity. The convolution of (KOU8) gives

    R^(1-sigma)partial_R m_R+div_x A_R
                   =cR^(-sigma)(Gamma_R*m_R-m_R).

Combining this with the observed physical equation yields the exact
identity

    [partial_t+y.grad_x+R^(1-sigma)partial_R]m_R
       =L_(q_m)^*m_R
            +cR^(-sigma)(Gamma_R*m_R-m_R)+P_R*S.    (KOU10)

The posterior velocity row q_m is the usual positive conditional row
obtained by convolving k mu and dividing by m_R. It remains increment
even and has the same stable bounds (or GMS's same truncated support).
The original jump still changes only velocity; the extra FULL-phase
operator in (KOU10) is common observation noise.

For an actual recent cohort satisfying RAD's phase equation,

    (partial_t+partial_h)nu_h+div_x(V nu_h)
                                      =L^*nu_h+(S0-nu_h)/h,

set R(h)=(sigma h)^(1/sigma). Since R'(h)=R^(1-sigma),
the observed pair obeys

    (partial_t+partial_h+y.grad_x)m_h
       =L_(q_m)^*m_h+K_h^*m_h+S_h,

    (partial_t+partial_h+y.grad_x)n_h
       =L_(q_n)^*n_h+K_h^*n_h+(S0_h-n_h)/h,         (KOU11)

where K_h^*f=cR(h)^(-sigma)(Gamma_R*f-f).
Thus BOTH equations have the STANDARD current y times their observed
mass. There is no residual transport commutator in their perspective
entropy identity. This is an algebraic consequence of the positive
noise evolution; no original measure is replaced by its velocity
potential in the physical equation.

## KOU5. Entropy scope and the still-unpaid source limit

The additional K_h contribution to every convex perspective entropy is
nonpositive, by the usual common-kernel Bregman identity. The original
different-row collision term is estimated by OCE: (KOU6)--(KOU7) give
vertical log-score bounds C/R, C/R^2 and polynomial shift comparisons.
Therefore its logarithmic-entropy remainder is at most

    C R(h)^(-sigma) mass(nu_h)<=C/h.

The small-power version has coefficient C(p-1)R(h)^(-sigma)H_p,
for p-1 small enough relative to sigma and D+tau. Its age damping can
therefore absorb that coefficient after choosing p sufficiently close
to one. All physical-time traces and source terms remain.

The construction DOES NOT transfer HSC/TSE's raw-base source bound to
this joint observation. P_R mixes base fibers whose hyperplanes may
differ. Its position radius is of order h^(1+1/sigma), and that radius
cannot be set to zero while preserving (KOU11). HSC's convergence
takes base blur to zero at each fixed h,R; it supplies no uniform rate
on this diagonal.

In particular, a uniform positive-source budget along (KOU11) would
be a NEW substantive statement. Together with the entropy equation it
would be powerful: the actual retained transverse source is singular
relative to the old phase occupation, so an eventual uniform phase
entropy along any vanishing joint observation would contradict lower
semicontinuity. No such source budget or contradiction is asserted here.

The gained interface is precise: a positive, finite-variance observation
with rigorously controlled scores cancels the exact current, reducing
this route to the joint-source estimate and its physical trace terms.
The original unblurred kinetic Holder problem remains unresolved.
