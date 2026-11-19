# Raw optimizer moments below two and the actual endpoint logarithm

Date: 19 November 2026 UTC. Author: `/root/receiving`.
Identifier: **RMO32**, version 1.
Status: auxiliary actual-optimizer moment theorem and same-prior endpoint
estimate. Independent audit requested. The signed native reserve-minus-
endpoint history gate remains OPEN.

The exact raw L2 countercalibration in CMM32 does not prevent a uniform
bound at every fixed exponent below two. The first part proves that
bound by retaining the optimizer's first-order condition. The second
part identifies the correct own-noise endpoint tail for NQF: exponential
up to constants, rather than exp(-c J log J). The resulting endpoint
bound is a Bayes-risk logarithm with the SAME prior and real optimizer.

## 1. Exact inputs

Use CMM32, `receiving_centered_hinge_moments_and_raw_optimizer_boundary.md`,
blob `42a830b2fbd09a3a6ce4c9d78db1fc79f3233988`; LHE32,
`receiving_live_hinge_causal_endpoint_and_fine_floor.md`, blob
`043c043acf9133656bee73882514d2e01e59097a`; and NQF32/HLS32/HLC32
at the exact versions cited in HCE32. Their complete proofs were read.

For a live subprobability mu and probability observation K, let P=K*mu.
At an output with P>0 use its actual posterior law of the raw W. Set

    A_a(W)=delta^(-1)dist(W,[a,a+1-delta]),
    a in [-eta,delta+eta],        delta in (0,1), eta>=0,
    Q>=3 integer, p=Q-1, c_Q=2^p,
    ell_a=c_Q A_a^Q.

Let a_y be an actual minimizer of E[ell_a|y]. No clipping of W is
performed. Assume the original overshoot O=dist(W,[0,1]) has the
unconditional moments

    E O^k<=(C_m alpha k)^k,
                      1<=k<=ceil(rp),               (RMO1)

for one fixed 1<r<2. For the native application these are AHB/NPF's
actual maximum-overshoot moments after the fixed-alpha classical limit.
The original box error is removed in that order. The moment constants
are independent of the observation and its posterior.

## 2. A pointwise compensated-power inequality

At a fixed output put u=a_y/delta, zeta=O/delta, and define the signed
normalized derivative

    Y=2^p[1_(W<a_y)A_(a_y)^p
                   -1_(W>a_y+1-delta)A_(a_y)^p].

Its pointwise range is

    -[2(1-u+zeta)_+]^p<=Y<=[2(u+zeta)_+]^p.          (RMO2)

There are C_r<infinity and a scalar lambda=lambda(u,p), positive for
u>1/2 and negative for u<1/2, such that EVERY Y in RMO2 obeys

    |Y|^r-lambda Y<=2(1+C_r zeta)^(rp).              (RMO3)

At u=1/2 either of the choices below is adequate. The constants depend
on r but not on p,u,zeta or the posterior.

Here is an explicit proof. By reflection it suffices to take u>=1/2.
For 1/2<=u<=1 write s=u-1/2, v=1-u and choose

    kappa=(2-r)/4,
    theta=(2-r)/(4(r-1)),
    B=v+kappa s,      U=u+theta s,
    lambda=(2B)^(-p)>0.

Then B>=kappa/2. Also

    (2U)^(r-1)(2B)<=1.                               (RMO4)

Indeed with x=2s in [0,1] the left side is
`[1+(1+theta)x]^(r-1)[1-(1-kappa)x]`. Its logarithmic derivative
is decreasing, and at zero it equals -(2-r)/2<0.

For Y>=0 and zeta<=theta s, RMO2 and RMO4 give
`Y^(r-1)<=lambda`, so the left side of RMO3 is nonpositive.
If zeta>theta s, then
`2(u+zeta)<=1+2(1+1/theta)zeta`, which bounds its positive part by
the corresponding power rp. For Y<=0,

    |Y|^r+lambda|Y|
       <=[2(v+zeta)]^(rp)+[(v+zeta)/B]^p
       <=(1+2zeta)^(rp)+(1+2zeta/kappa)^p.

This proves RMO3 in that interval after increasing C_r.

For u>=1 take `lambda=(4u)^(p(r-1))`. A positive Y contributes
nonpositively when zeta<=u; otherwise its r-th power is at most
`(4zeta)^(rp)`. For negative Y one must have zeta>=u-1, and

    |Y|^r<=(2zeta)^(rp),
    lambda|Y|
       <=[2*4^(r-1) zeta(1+zeta)^(r-1)]^p
       <=(1+C_r zeta)^(rp).

The last inequality follows, for example, by choosing
`C_r>=max(1,2*4^(r-1))`: its base is bounded by
`(1+C_r zeta)(1+C_r zeta)^(r-1)`.
Reflecting u to 1-u and Y to -Y proves the other half-line.
This establishes the pointwise inequality without a bounded raw range.

## 3. Cancellation at the REAL constrained minimizer

At an interior minimizer the first-order condition is E[Y|y]=0.
At the lower decision boundary u=-eta/delta<=0 it is E[Y|y]>=0,
where lambda<0; at the upper boundary u=1+eta/delta>=1 it is
E[Y|y]<=0, where lambda>0. Thus always

                    lambda E[Y|y]<=0.               (RMO5)

Taking the actual posterior expectation in RMO3, then integrating
against P(y)dy, gives

    int P(y)E[|Y|^r|y]dy
                <=2 E(1+C_r O/delta)^(rp).          (RMO6)

This is the needed use of optimality. A conditional overshoot moment
was NOT assumed. Integration in output returns precisely the original
unconditional overshoot law because K is normalized.

Let n=ceil(rp). The binomial argument of CMM3 yields

    E(1+C_r O/delta)^n<=2
    if e C_r C_m alpha n/delta<=1/2.

Since rp<=n, RMO6 proves the uniform bound

    int P E|Y|^r<=4.                                 (RMO7)

For `Q~c log(1/alpha)` and `delta=D alpha log(1/alpha)`, this condition
holds for sufficiently small fixed c/D, depending on r and C_m. The
native moment range includes n<2Q for small alpha. The expanded
decision range eta may be large relative to delta: RMO3--7 remain
uniform in u and hence do not introduce a hidden eta/delta factor.

The true normalized loss satisfies

                    ell_(a_y)=(1/2)|Y|^(Q/(Q-1)).

Therefore for every fixed 1<s<2, choose r with s<r<2 and take Q large
enough that `s Q/(Q-1)<=r`. Holder and RMO7 give

    int dy int mu(dz)K(y-z)ell_(a_y)(W(z))^s<=C_s.    (RMO8)

This is an ACTUAL-optimizer raw moment theorem. It is compatible with
CMM's failure at the endpoint r=2; the constants deteriorate as r
approaches two. The actual first-variation source estimate CMM5--6
also remains available.

## 4. Exact endpoint identity for the normalized causal hard-cap law

Now use NQF's density with fixed structural intensity
`t=a c^(-sigma)>=T_0`, in the admissible regime of the NQF/HLS moment
theorems, and write p_t for its normalized density at age one. Its Levy measure
before multiplication by t is

    M_1=int_0^1 int_(|w|<=s^(1/sigma))
                              delta_((s-1)w,w)nu(dw)ds.

Let b(w)=t 1_(|w|<=1), and define

    J(z)=L_b p_t(z)/p_t(z),    J_+=max(J,0).

At actual age h, exact kinetic scaling gives

    h L_(b_h)K_h(z)/K_h(z)=J(S_h^(-1)z),              (RMO9)

where `S_h=c diag(h^(1+1/sigma)Id_x,h^(1/sigma)Id_v)`.
The distribution of the right side under K_h is independent of h.

The causal commutator at the delta input gives
`v.grad_x K_h=partial_h K_h-L_(b_h)K_h`. Combining this with the
exact scaling derivative at h=1 yields the useful pointwise identity

    J(z)=-d(1+2/sigma)
       -[(1+1/sigma)x+v].grad_x log p_t(z)
       -(v/sigma).grad_v log p_t(z).                 (RMO10)

Thus HLS's first-score bound proves

    J_+(z)<=C(1+|z|)log(3+|z|).                      (RMO11)

This avoids the much weaker exponential-of-score bound obtained by
estimating each endpoint translation separately.

All jumps of M_1 have bounded phase norm and finite second moment.
Its cumulant therefore satisfies
`log E exp(theta Z_j)<=C theta^2 exp(R_0|theta|)` in each coordinate.
Chernoff with theta a small fixed multiple of log(3+R), followed by
a finite coordinate union, gives

    P_(p_t)(|Z|>R)<=C exp[-c R log(3+R)].              (RMO12)

Equations RMO11--12 imply the EXPONENTIAL endpoint tail

    P_(p_t)(J_+>s)<=C exp(-c s),
    E_(p_t) exp(c_0 J_+)<=C                           (RMO13)

for a sufficiently small c_0>0. The negative part of J is bounded
by HCE's paired-kernel lower bound. In particular every fixed
absolute endpoint moment under its OWN noise is finite.

## 5. The exponential endpoint scale is sharp up to constants

For completeness this is not merely a rough tail estimate that can
be replaced by exp(-c J log J). Consider vertical tilts
`theta_R=R e_(v,1)` and put `z_R=t grad C(theta_R)`, where C is
the unit-M_1 cumulant. At these tilts, integration in the birth age
first gives

    C(R)=int_(|w|<=1)(1-|w|^sigma)
                               [cosh(Rw_1)-1]nu(dw).

Write
`E_end(R)=int_(|w|<=1)[cosh(Rw_1)-1]nu(dw)`.
Elementary Laplace bounds at the two caps w=+/-e_1 give

    E_end(R) asymp exp(R)R^(-(d+1)/2),
    C(R) asymp exp(R)R^(-(d+3)/2),
    C'(R) asymp C(R),       R large.                  (RMO14)

For example set w_1=1-u/R and w_perp=y/sqrt(R) in a fixed cap.
The transverse cross-section contributes R^(-(d-1)/2), the radial
integration contributes R^(-1), and the factor 1-|w|^sigma contributes
one additional R^(-1). Outside the caps the exponential is smaller;
near zero its integrand is quadratically integrable. The same cap
bounds apply after differentiating once, since w_1 is bounded away
from zero there. These statements are two-sided bounds; no unproved
asymptotic expansion is needed.

In fact there is also an EXACT identity. Scaling w=s^(1/sigma)u in
the birth-age integral gives

    C(R)=sigma int_0^R E_end(y)dy/y,
    R C'(R)=sigma E_end(R).                          (RMO14a)

Together with the cap bounds this shows
`C(R)/E_end(R)->0`. The saddlepoint rate obeys

    I_R=theta_R.z_R-t C(theta_R)
        =t[R C'(R)-C(R)] asymp t E_end(R),
    |z_R| asymp I_R/R.                               (RMO15)

The velocity component supplies the lower bound in the second relation;
the phase jump norm and the same cap estimates give its upper bound.
HLC gives `grad log p_t(z_R)=-theta_R+O(1)`. Inserting this into
RMO10 therefore yields

    J(z_R)=(t/sigma)R C'(R)+O(|z_R|+1) asymp I_R.     (RMO16)

The exact positive saddlepoint inversion and HLS's lower Fourier
integral bound give
`p_t(z_R)>=c exp(-I_R)det(D^2C(theta_R))^(-1/2)`.
The Hessian norm is at most C exp(R), so the logarithmic determinant
cost is O(R), negligible compared with I_R. Hence
`p_t(z_R)>=exp(-C I_R)` for large R.

On a phase ball of radius 1/R about z_R, HLC's bounded log Hessian
keeps the density within a fixed factor. Differentiating RMO10 shows
that J varies by at most `C(1+|z_R|/R)=o(I_R)` on that ball. Its
volume costs only a power of R. Consequently

    P_(p_t)(J_+>=c I_R)>=exp(-C I_R).                 (RMO17)

As I_R tends to infinity, RMO17 excludes any universal upper tail
`C exp(-c s log s)` for J_+. Its correct own-noise Orlicz scale is
exponential, up to constants. More precisely RMO14a and RMO16 give

    I_R/(t E_end(R))->sigma,
    J(z_R)/(t E_end(R))->1,        I_R/J(z_R)->sigma.  (RMO17a)

The same ball argument then shows `E exp(eta J_+)=infinity` for
every eta>sigma. Indeed its contribution from that one ball is at
least `exp[(eta/sigma-1-o(1))I_R]`. The upper and lower Fourier
integral bounds also give logarithmic ball probability `-I_R+O(R)`.
Hence a generic inequality for bounded nonnegative weights of mean B
of the form `E ell J_+<=gamma B log(1/B)+O(B)` must have
gamma>=1/sigma: choose the indicator of these balls. This is a
weight-class calibration, not a claim that a native optimizer attains
that coefficient. All these conclusions concern the endpoint under
its OWN noise, not a hypothetical law under an unrelated prior.

## 6. A finite same-prior endpoint with a precise risk logarithm

Let Bcal=int B be the actual optimized risk, and assume the RMO8
uniform Ls bound for some fixed s>1. LHE's exact endpoint is

    E_b=int dy int mu(dz)ell_(a_y)(W(z))
                                      L_(b_h)K_h(y-z).

Under the SAME joint observation measure, RMO9 and Holder imply
absolute finiteness. To justify passage of the finite-annulus regret
identity as well, write J_(>r) for the normalized endpoint with its
inner marks removed. HCE's paired lower bound gives

    J_(<=r)>=-C r^(2-sigma),
    J_(>r)<=J+C r^(2-sigma),       J_(>r)>=-C.

Thus `|J_(>r)|<=J_++C` for r<=1. RMO8 and RMO13 dominate this
sequence against the actual loss. Dominated convergence identifies
the full limit with the nonnegative regret in LHE8 and proves E_b>=0.
This step does not infer annular convergence solely from finiteness
of the final signed generator.

To get the useful size, split at J_+=R. The low part is at most
R Bcal/h. If s'=s/(s-1), RMO8 and RMO13 bound the high part by

    (C_s/h)[E J_+^(s')1_(J_+>R)]^(1/s')
                              <=(C_s/h)exp(-c_s R),

after increasing the constant for R>=1. Choose R a sufficiently
large fixed multiple of log(C_s/Bcal). It follows that

    0<=E_b(t,h)
       <=(C_s/h)Bcal(t,h)[1+log(C_s/Bcal(t,h))].       (RMO18)

The convention at Bcal=0 is zero. CMM's centered bound allows Bcal<=1;
the constant inside the logarithm can be enlarged accordingly. Every
constant here is independent of the prior's singularity, the stage j,
and alpha once the declared c/D condition holds. The kernel parameters
remain fixed and their constants are not asserted small.

For the class of arbitrary nonnegative weights with uniformly bounded
Ls norm, the logarithm cannot be improved using only the own-noise
tail: take the bounded weight 1_(J_+>=c I_R). RMO13 and RMO17 give
mean B between two exponentials in I_R, while its J-weighted mean is
at least c I_R B. This calibrates the generic Holder/Orlicz inference.
It is NOT a construction of a native optimized hinge saturating RMO18.

## 7. Remaining joint-history obligation

RMO18 is an upper bound for the adverse endpoint ALONE. It is not
proportional to Bcal with a fixed constant, and it does not establish
the signed reserve-minus-endpoint bound LHE13. A changed scalar fine
clock must retain this logarithm, all source/receiver weights, and the
physical time endpoints.

For example the hypothetical scalar inequality along h=T-t,
`dB/dt>=-(gamma/h)B log(C/B)`, gives only

    B(T-h,h)>=C exp[-log(C/B(0,T))(T/h)^gamma].         (RMO19)

The generic endpoint information cannot force gamma<1/sigma, by
RMO17a. NPF's actual hard-cap noise cutoff is
`|N|<=h_f^(-1/(2sigma))`, whose tail estimate has exponent
`h_f^(-1/(2sigma))log(1/h_f)`. Even moving that cutoff outward while
requiring shrinking physical noise allows a fixed power strictly
below 1/sigma. Those displayed noise-tail certificates alone do not
beat the RMO19 lower scale at gamma>=1/sigma. The additional bad-phase,
source and receiving terms would have to be paid too. This comparison
is not a no-go theorem for the native problem or a joint current bound.
The actual positive power/native receiving reserve may improve the
combined current; no such absorption is inferred from the moment
theorem or the endpoint estimate alone.
