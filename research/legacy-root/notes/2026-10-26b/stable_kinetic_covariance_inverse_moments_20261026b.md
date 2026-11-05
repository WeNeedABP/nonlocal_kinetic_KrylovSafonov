# Inverse moments of an all-dimensional stable kinetic covariance

Date: 2026-10-26. Author: `/root/alternative_analysis/flatness_independent`.
Status: complete elementary written proof, author checked; separate audit
requested. The primary finite-frame argument was supplied by `/root` and
developed and checked here. The deterministic-net proof was independently
derived by this author and is retained as a cross-check. This is a
covariance-probe lemma, not a kinetic Hölder theorem.

## SCM1. Object and precise conclusion

Fix d>=1, sigma in (0,2), alpha=sigma/2 in (0,1), and c_alpha>0.
Let N be a Poisson random measure on
`[0,1] times (0,infinity) times S^(d-1)` with deterministic intensity

    du c_alpha q^(-1-alpha)dq dtheta/2,

where dtheta is the rotation-invariant surface measure (the two counting
atoms when d=1). Write

    z(u,theta)=(-u theta,theta) in R^(2d),
    C=int q z(u,theta)z(u,theta)^T N(du,dq,dtheta).        (SCM1.1)

Then C is a finite symmetric positive-definite matrix almost surely. For
every p>0,

    E lambda_min(C)^(-p) < infinity.                    (SCM1.2)

More strongly, with beta=alpha/(1-alpha), there are structural constants
c,C_*>0 such that

    P{lambda_min(C)<=epsilon}
        <= C_* exp[-c epsilon^(-beta)],  0<epsilon<=1.   (SCM1.3)

In particular `E exp[c' lambda_min(C)^(-beta)]<infinity` for some c'>0.
All constants depend only on d,alpha,c_alpha (and p for an inverse moment).
No independence of the eigenvalue and the trace is asserted or needed.

## SCM1F. Primary proof by finitely many robust frame boxes

The trace contributed by an atom is at most 2q. Small atoms have finite
expected total trace because alpha<1, while atoms with q>1 are finite in
number almost surely. Thus C is a finite positive-semidefinite matrix.

Choose r_1=1/4 and r_2=3/4, and the 2d frame centers

    p_(i,k)=(-r_i e_k,e_k),        i=1,2, k=1,...,d.

For every xi=(a,b) with |xi|=1,

    sum_(i,k) |xi dot p_(i,k)|^2
       =(5/8)|a|^2-2a dot b+2|b|^2 >=mu,
    mu=(21-sqrt(377))/16>0.

This is the lower eigenvalue of `[[5/8,-1],[-1,2]]`, applied in each
coordinate. Consequently some frame center satisfies

    |xi dot p_(i,k)| >= kappa,       kappa=sqrt(mu/(2d)).

Choose pairwise disjoint positive-measure time/direction boxes B_(i,k)
about (r_i,e_k), with time intervals inside (0,1), such that

    |z(u,theta)-p_(i,k)| <=kappa/2 on B_(i,k).            (SCM1F.1)

This is possible by continuity: the two time centers are separated, and
for a fixed time center the d spherical caps around e_k can be disjoint.
In d=1 the cap is just the positive atom of S^0, of positive counting
measure. Choose equal time widths and congruent caps, so every box has
the same positive product measure.

Let

    S_(i,k)=int_(B_(i,k)) int_0^infinity q N(du,dq,dtheta).

The 2d variables are independent positive alpha-stable masses, with the
same Laplace transform

    E exp(-t S_(i,k))=exp(-a_0 t^alpha),
    a_0=[c_alpha Gamma(1-alpha)/(2alpha)] |B_(i,k)|>0.     (SCM1F.2)

Here |B| is its product time/surface measure; the factor 1/2 remains in
a_0. The Poisson formula follows first on finite q-annuli and then by
monotone convergence, using
`int_0^infinity(1-exp(-tq))q^(-1-alpha)dq`
`=Gamma(1-alpha)t^alpha/alpha`.

For any unit xi, select the center with |xi dot p_j|>=kappa. Equation
(SCM1F.1) makes |xi dot z|>=kappa/2 on its entire box. Nonnegativity of
all covariance contributions gives, PATHWISE,

    xi^T C xi >=(kappa^2/4) S_j
                 >=(kappa^2/4) min_j S_j.

It follows simultaneously for every unit direction that

    C >= (kappa^2/4)(min_j S_j) I_(2d).                 (SCM1F.3)

This finite-frame argument directly controls the random minimizing
direction. No trace cutoff or net is necessary for the primary proof.

For p>0, the elementary Gamma integral and Tonelli give

    E S_j^(-p)
       =Gamma(p/alpha)/[alpha Gamma(p)] a_0^(-p/alpha).

The finite result also implies S_j>0 almost surely. Therefore

    E lambda_min(C)^(-p)
      <=(4/kappa^2)^p sum_j E S_j^(-p)
      <=2d (4/kappa^2)^p
           Gamma(p/alpha)/[alpha Gamma(p)] a_0^(-p/alpha).
                                                               (SCM1F.4)

For the stronger tail, exponential Markov applied to (SCM1F.2), with
`t=(a_0 alpha/epsilon)^(1/(1-alpha))`, gives
`P{S_j<=epsilon}<=exp(-c epsilon^(-beta))`, beta=alpha/(1-alpha).
Equation (SCM1F.3) and the finite union bound imply (SCM1.3), after
adjusting c. An exponential moment of lambda_min(C)^(-beta) then follows
by integrating that tail. This proves all of SCM1.

SCM2--SCM6 retain a separate deterministic-net proof as an optional
cross-check. SCM7 records the time scaling used in applications.

## SCM2. Optional cross-check: fixed-direction Laplace transforms

The matrix trace contributed by one atom is q(1+u^2)<=2q. At q<=1,
the integral of this trace against the intensity is finite, because
`int_0^1 q q^(-1-alpha)dq=1/(1-alpha)`. Hence the small-atom trace sum
is finite almost surely. At q>1 the total intensity is finite, so there
are finitely many such atoms almost surely, each with finite mark q.
Thus C is a finite positive-semidefinite matrix almost surely. Its
ordinary expected trace is infinite; no first-moment Markov bound for
the full trace will be used.

For t>=0 and a unit vector xi=(a,b) in R^(2d), the Poisson exponential
formula gives

    E exp[-t xi^T C xi]
      = exp[-kappa_(d,alpha) t^alpha
                       int_0^1 |b-u a|^(2alpha)du],     (SCM2.1)

where

    kappa_(d,alpha)
      = c_alpha Gamma(1-alpha)/(2alpha)
           int_(S^(d-1)) |theta_1|^(2alpha)dtheta >0.

Indeed `int_0^infinity (1-exp(-Aq))q^(-1-alpha)dq`
equals `Gamma(1-alpha) A^alpha/alpha`. One may verify the formula first
on 1/n<=q<=n, where the measure is finite, and then use monotone convergence
of the positive quadratic forms and dominated convergence of their bounded
exponentials. Rotation invariance gives the displayed angular integral.

The factor in the u-integral has a uniform strictly positive lower bound.
For |a|^2+|b|^2=1, one has |b-u a|<=sqrt(2) and

    int_0^1 |b-u a|^2du
       = |a|^2/3-a dot b+|b|^2
       >= [(4-sqrt(13))/6](|a|^2+|b|^2).

The last number is the smaller eigenvalue of the scalar matrix
`[[1/3,-1/2],[-1/2,1]]`. Since 2alpha=sigma<2,

    int_0^1 |b-u a|^sigma du
       >= 2^((sigma-2)/2) (4-sqrt(13))/6 =:m_sigma>0.    (SCM2.2)

Its upper bound is 2^(sigma/2). Therefore the Laplace exponent in
(SCM2.1) lies between k_0 t^alpha and k_1 t^alpha, with fixed positive
k_0,k_1, uniformly over the entire unit sphere in R^(2d).

## SCM3. Uniform small-ball bound in a fixed direction

For Z_xi=xi^T C xi and every t>0, exponential Markov gives

    P{Z_xi<=epsilon}
       <= exp[t epsilon-k_0 t^alpha].                  (SCM3.1)

Choose `t=(k_0 alpha/epsilon)^(1/(1-alpha))`. The exponent equals

    -(1-alpha)k_0(k_0 alpha)^(alpha/(1-alpha))
             epsilon^(-alpha/(1-alpha)).

Consequently

    P{Z_xi<=epsilon}<=exp[-c_0 epsilon^(-beta)]           (SCM3.2)

for every unit xi and epsilon>0, with c_0>0 independent of xi.
This is an UNCONDITIONAL fixed-direction estimate. It will not be applied
to a random minimizing direction without a deterministic covering argument.

## SCM4. Trace tail without a finite trace expectation

The same Poisson formula gives

    E exp[-t tr C]=exp[-k_tr t^alpha],                  (SCM4.1)

where

    k_tr=c_alpha Gamma(1-alpha)/(2alpha)
            |S^(d-1)| int_0^1 (1+u^2)^alpha du.

For R>0, use the bounded increasing function 1-exp(-Z/R):

    P{tr C>R}
      <= (1-exp(-1))^(-1) E[1-exp(-tr C/R)]
      <= C R^(-alpha).                                (SCM4.2)

The last inequality follows from 1-exp(-x)<=x. This avoids the false
assumption that E tr C is finite.

## SCM5. Deterministic nets and all inverse moments

Put n=2d. For every 0<delta<=1, the unit sphere has a deterministic
Euclidean delta-net with at most `(1+2/delta)^n` points. To see this,
take a maximal delta-separated set; the disjoint balls of radius delta/2
about its points fit inside the ball of radius 1+delta/2. Maximality
gives the covering property and volume comparison gives the cardinality.

Take 0<epsilon<=1, R>=1, and delta=epsilon/(4R). If tr C<=R, then
||C||<=R. For unit xi,eta,

    |xi^T C xi-eta^T C eta|<=2R |xi-eta|.               (SCM5.1)

If also lambda_min(C)<=epsilon, choose a unit eigenvector xi for the
least eigenvalue and then a net point eta within delta. Equation
(SCM5.1) gives eta^T C eta<=3epsilon/2<=2epsilon. Hence, using only
unconditional fixed-direction probabilities after the union bound,

    P{lambda_min(C)<=epsilon}
      <= C R^(-alpha)
           +(9R/epsilon)^n exp[-c epsilon^(-beta)].      (SCM5.2)

No conditional law given tr C<=R is substituted into (SCM3.2). The trace
restriction is simply dropped from each event on the right after the
deterministic net has been chosen.

The polynomial choice `R=epsilon^(-m)` gives

    P{lambda_min(C)<=epsilon}
      <= C epsilon^(m alpha)
          +9^n epsilon^(-n(m+1))
                    exp[-c epsilon^(-beta)].           (SCM5.3)

For a given p>0, choose any m with m alpha>p. The identity/bound

    E lambda_min(C)^(-p)
      <=1+p int_0^1 epsilon^(-p-1)
                     P{lambda_min(C)<=epsilon}d epsilon

then gives a finite result. The stretched exponential integrates against
every fixed inverse power. Equation (SCM5.3) also forces
P{lambda_min(C)=0}=0, by sending epsilon to zero. Thus both positive
definiteness and (SCM1.2) have been proved without a random-direction gap.

## SCM6. Stronger eigenvalue tail

One can optimize the cutoff in (SCM5.2). Let

    R=exp[k epsilon^(-beta)],

where k>0 is sufficiently small, for example k=c/(4n) with the c from
(SCM5.2). The trace term is bounded by
`C exp[-alpha k epsilon^(-beta)]`. The logarithm of the net term is

    n log 9+n log(1/epsilon)+nk epsilon^(-beta)
                                      -c epsilon^(-beta).

For sufficiently small epsilon the logarithmic prefactor is at most
`(c/4)epsilon^(-beta)`, so the whole expression is at most
`-(c/2)epsilon^(-beta)`. Enlarge the multiplicative constant on the
remaining compact epsilon interval to obtain (SCM1.3).

For Z=lambda_min(C)^(-beta), this is an exponential upper tail for large
Z. Integration of its tail shows E exp(c'Z)<infinity whenever c'>0 is
sufficiently small. This strengthening is not required for the all-p
inverse-moment conclusion but may be useful for subsequent truncations.

## SCM7. Exact kinetic time scaling

Let C_h be the same Poisson covariance with the u-integral over [0,h]
instead of [0,1], using the same deterministic intensity normalization.
Put

    D_h=diag(h I_d,I_d).

The substitution u=hv, q=h^(1/alpha)z preserves the Poisson intensity:

    h h^(1/alpha) [h^(1/alpha)]^(-1-alpha)=1.

The vector (-u theta,theta) is D_h(-v theta,theta). Thus

    C_h  =_law  h^(1/alpha) D_h C_1 D_h.                (SCM7.1)

This is equality in distribution; no equality for an unchanged underlying
Poisson realization is claimed. In particular,

    E lambda_min(C_h)^(-p)
      <= C_p h^(-p/alpha) min(h^2,1)^(-p).               (SCM7.2)

For 0<h<=1, the right side is `C_p h^(-p(2+1/alpha))`, equivalently
`C_p h^(-p(2+2/sigma))`. The sharper anisotropic statement is

    E ||(D_h^(-1) C_h D_h^(-1))^(-1)||^p
         = h^(-p/alpha) E ||C_1^(-1)||^p.               (SCM7.3)

For a deterministic xi=(a,b), (SCM7.1) also implies

    E (xi^T C_h^(-1)xi)^p
       <= C_p h^(-p/alpha)(h^(-2)|a|^2+|b|^2)^p.       (SCM7.4)

Finally det C_h has the distribution
`h^(2d/alpha+2d) det C_1`; its inverse moments are finite, since
det C_1>=lambda_min(C_1)^(2d).

## Scope for subsequent covariance applications

The proof concerns the explicitly specified independent Poisson covariance
with deterministic intensity. It does not separate a solution-dependent
color from a correlated random covariance, freeze a posterior law, or
justify any exchange involving an evolving coefficient-dependent prior.
If another positive-semidefinite covariance is proved to dominate this one
pathwise, the inverse-eigenvalue bounds transfer by matrix order, but such
a domination must be established in that separate application. No such
additional claim is assumed here.
